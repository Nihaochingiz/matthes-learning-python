## EXCEPT WHERE OTHERWISE STATED, THE INFORMATION AND SOURCE CODE CONTAINED
## HEREIN AND IN RELATED FILES IS THE EXCLUSIVE PROPERTY OF PARAGON SOFTWARE
## GROUP COMPANY AND MAY NOT BE EXAMINED, DISTRIBUTED, DISCLOSED, OR REPRODUCED
## IN WHOLE OR IN PART WITHOUT EXPLICIT WRITTEN AUTHORIZATION FROM THE COMPANY.
##
## Copyright (c) 1994-2025 Paragon Software Group, All rights reserved.
##
## UNLESS OTHERWISE AGREED IN A WRITING SIGNED BY THE PARTIES, THIS SOFTWARE IS
## PROVIDED "AS-IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
## LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A
## PARTICULAR PURPOSE, ALL OF WHICH ARE HEREBY DISCLAIMED. IN NO EVENT SHALL THE
## AUTHOR BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
## CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
## SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
## INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
## CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
## ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF NOT ADVISED OF
## THE POSSIBILITY OF SUCH DAMAGE.

import traceback
import httpx
import asyncio
import datetime
from paragon_lowcode_python_sdk.entity_context.entities_query import EntitiesQuery, EntitiesOptions, AttributeValueQueryFilter, ReferencedToQueryFilter
from paragon_registry_python_sdk import CredentialsV2Dto, PasswordResetRequestDto
from paragon_registry_python_sdk.paragon_registry_customer_sdk.registry_customer_v2_client import RegistryCustomerV2Client

def get_value(entity, attribute_name: str) -> str | None:
    if attribute_name in entity.attributes:
        return entity.attributes[attribute_name][0].value_locales[None].value
    else:
        return None

def filter_entities_with_key(entities, key_value):
    return list(filter(lambda entity:
        entity.attributes['TENANT_SETTINGS_KEY'][0].value_locales[None].value == key_value, entities))[0]

result = {}
statusCode = 200
status = 'Success'

try:

    email = inputAttrs.email

    contextSchemator = create_context('paragon-schemator')

    tenantSettings = contextSchemator.find(
        entities_query = EntitiesQuery(
            locale='EN_US',
            entities_by_entity_type_keys=['TENANT_SETTINGS'],
            entities_by_attribute_values = [
                AttributeValueQueryFilter(attribute_key='TENANT_SETTINGS_KEY', value='CUSTOMER_PREFIX'),
                AttributeValueQueryFilter(attribute_key='TENANT_SETTINGS_KEY', value='BUSINESS_PREFIX'),
                AttributeValueQueryFilter(attribute_key='TENANT_SETTINGS_KEY', value='PUBLIC_DOMAIN'),
                AttributeValueQueryFilter(attribute_key='TENANT_SETTINGS_KEY', value='REGISTRY_MAINTENANCE_MODE'),
                AttributeValueQueryFilter(attribute_key='TENANT_SETTINGS_KEY', value='PROFILE_NOT_FOUND_USER')],      
            entities_options=EntitiesOptions(include_attribute_values_by_attribute_keys=['TENANT_SETTINGS_KEY', 'TENANT_SETTINGS_VALUE'])
        )    
    )

    if len(tenantSettings) == 0:
        statusCode = 429
        print ('No CUSTOMER_PREFIX, BUSINESS_PREFIX or PUBLIC_DOMAIN tenant setting was found')
        error ('Some error occurred. Contact administrator')

    customerPrefix = filter_entities_with_key(tenantSettings, 'CUSTOMER_PREFIX')
    customerPrefixValue = get_value(customerPrefix, 'TENANT_SETTINGS_VALUE')

    businessPrefix = filter_entities_with_key(tenantSettings, 'BUSINESS_PREFIX')
    businessPrefixValue = get_value(businessPrefix, 'TENANT_SETTINGS_VALUE')

    publicDomain = filter_entities_with_key(tenantSettings, 'PUBLIC_DOMAIN')
    publicDomainValue = get_value(publicDomain, 'TENANT_SETTINGS_VALUE')

    registryMaintenanceMode = filter_entities_with_key(tenantSettings, 'REGISTRY_MAINTENANCE_MODE')
    registryMaintenanceModeValue = get_value(registryMaintenanceMode, 'TENANT_SETTINGS_VALUE')

    profileNotFoundUser = filter_entities_with_key(tenantSettings, 'PROFILE_NOT_FOUND_USER')
    profileNotFoundUserValue = get_value(profileNotFoundUser, 'TENANT_SETTINGS_VALUE')

    if registryMaintenanceModeValue:
        if registryMaintenanceModeValue == 'ON':
          statusCode = 503
          print ('Cannot reset password while in maintenance mode')
          error ('Cannot reset password while in maintenance mode')

    user = None

    find_filter = customerFilter()
    find_filter.emails = [email]
    
    existing_users = findUsers(find_filter)

    if existing_users:
        user = existing_users[0]
        
        contextRegistry = create_context('paragon-registry')

        client = RegistryCustomerV2Client(
            business_id=businessId,
            url=contextRegistry.registry_client.url,
            credentials=None,
            need_context=False)

        try:
            reset_request = PasswordResetRequestDto(
                login_or_email=email,
                context=None)
            asyncio.run(client.reset_password(request=reset_request))
        except httpx.HTTPStatusError as exc:
            statusCode = exc.response.status_code
            status = 'Failed'
            print(f'HTTP Exception for {exc.request.url} - {exc}')

        expirationDate = datetime.datetime.now() + datetime.timedelta(days=1)

        result = {
            'status': status,
            'statusCode': str(statusCode),
            'userId': user.id,
            'firstName': user.firstName,
            'lastName': user.lastName,
            'customerPrefix': customerPrefixValue,
            'businessPrefix': businessPrefixValue,
            'publicDomain': publicDomainValue,
            'expirationDate': expirationDate
        }
    
    else:
        if profileNotFoundUserValue:
            if profileNotFoundUserValue == 'ON':
                result = {
                    'status': 'UserNotFound',
                    'statusCode': str(statusCode)
                }
                print (f'User with such email {email} does not exists in Registry')
        else:
            print (f'User with such email {email} does not exists in Registry')
            error ('USER_NOT_FOUND')

except Exception as ex:
    print(f'Script failed with error: {str(ex)}\n{traceback.format_exc()}')
    result = {
        'status': 'Failed',
        'statusCode': str(statusCode)
    }

setResult(result)