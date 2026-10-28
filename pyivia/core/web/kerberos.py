""""
@copyright: IBM
"""

import logging

from pyivia.util.model import DataObject, Response
from pyivia.util.restclient import RESTClient

logger = logging.getLogger(__name__)

WGA_KERBEROS_CONFIG = "/wga/kerberos/config"
WGA_KERBEROS_KEYTAB = "/wga/kerberos/keytab"
ISAM_KERBEROS_CONFIG = "/isam/kerberos/config"
ISAM_KERBEROS_KEYTAB = "/isam/kerberos/keytab"

class Kerberos(object):

    KERBEROS_CONFIG = WGA_KERBEROS_CONFIG
    KERBEROS_KEYTAB = WGA_KERBEROS_KEYTAB

    def __init__(self, base_url, username, password):
        super(Kerberos, self).__init__()
        self._client = RESTClient(base_url, username, password)


    def create(self, section_id=None, subsection=None, name=None, value=None):
        '''
        Create a kerberos configuration property or subsection

        Args:
            section_id (:obj:`str`): The name of the section/subsection where the new subsection/property will be created
            subsection (:obj:`str`, optional): Name of new subsection to create. Required if creating a new subsection
            name (:obj:`str`, optional): Name of new property to add to section/subsection. Required if creating a new property
            value (:obj:`str`, optional): Value of new property to add to section/subsection. Required if creating a new property

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute

            If the request is successful the kerberos subsection/property is returned as JSON and can be accessed from
            the response.json attribute
        '''
        data = DataObject()
        data.add_value_not_empty("name", name)
        data.add_value_not_empty("subsection", subsection)
        data.add_value_string("value", value)

        response = self._client.post_json(f"{self.KERBEROS_CONFIG}/{section_id}", data.data)
        response.success = response.status_code == 200

        return response

    def update(self, section_id=None, value=None):
        '''
        Update a kerberos configuration property

        Args:
            section_id (:obj:`str`): The name of the section/subsection where the property will be updated
            value (:obj:`str`): Value of new property to add to section/subsection. Required if creating a new property

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute
        '''
        data = DataObject()
        data.add_value_string("value", value)

        response = self._client.put_json(f"{self.KERBEROS_CONFIG}/{section_id}", data.data)
        response.success = response.status_code == 200

        return response


    def get(self, section_id=None):
        '''
        Get a kerberos configuration property

        Args:
            section_id (:obj:`str`): The name of the section/subsection where the new subsection/property will be created.

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute

            If the request is successful the kerberos property is returned as JSON and can be accessed from
            the response.json attribute.
        '''
        response = self._client.get_json(f"{self.KERBEROS_CONFIG}/{section_id}")
        response.success = response.status_code == 200

        return response


    def delete(self, section_id=None):
        '''
        Delete a kerberos configuration property or section

        Args:
            section_id (:obj:`str`): The name of the section/property to be removed.

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute.
        '''
        response = self._client.delete_json(f"{self.KERBEROS_CONFIG}/{section_id}")
        response.success = response.status_code == 200

        return response


    def test(self, username=None, password=None):
        '''
        Test the Kerberos authentication of a web service principal using rest API.

        Args:
            username (:obj:`str`): The user to test authentication with
            password (:obj:`str`): The password to test authentication with

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute
        '''
        data = DataObject()
        data.add_value_string("username", username)
        data.add_value_string("password", password)

        endpoint = "/wga/kerberos/test"
        response = self._client.post_json(endpoint, data.data)
        response.success = response.status_code == 200

        return response


    def import_keytab(self, keytab_file=None):
        '''
        Import a Kerberos keyfile.

        Args:
            keytab_file (:obj:`str`): Fully qualified path to the Kerberos keyfile.

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute

            If the request is successful the mapping keytab file id is returned as JSON and can be accessed from
            the response.json attribute
        '''
        response = Response()
        if keytab_file is None:
            response.success = False
            return response
        
        try:
            with open(keytab_file, 'rb') as contents:
                files = {"keytab_file": contents}

                response = self._client.post_file(self.KERBEROS_KEYTAB, files=files)
                response.success = response.status_code == 200
        except IOError as e:
            logger.error(e)
            response.success = False

        return response


    def delete_keytab(self, keytab_id=None):
        '''
        Delete a Kerberos keyfile.

        Args:
            keytab_id (:obj:`str`): The ID of the keytab to be removed.

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute
        '''
        response = self._client.delete_json(f"{self.KERBEROS_KEYTAB}/{keytab_id}")
        response.success = response.status_code == 200

        return response


    def combine_keytab(self, new_name=None, keytab_files=[]):
        '''
        Combine a list of keytab files into a single keytab

        Args:
            new_name (:obj:`str`): The new name of the combined keytab file.
            keytab_files (:obj:`list` of :obj:`str`): List of existing keytab files to combine.

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute

            If the request is successful the new keytab file id returned as JSON and can be accessed from
            the response.json attribute
        '''
        data = DataObject()
        data.add_value_string("new_name", new_name)
        data.add_value_not_empty("keytab_files", keytab_files)

        response = self._client.put_json(self.KERBEROS_KEYTAB, data.data)
        response.success = response.status_code == 200

        return response


    def list_keytab(self):
        '''
        List all of the configured keytab files.

        Returns:
            :obj:`~requests.Response`: The response from verify identity access. 

            Success can be checked by examining the response.success boolean attribute

            If the request is successful the keytab files are returned as JSON and can be accessed from
            the response.json attribute
        '''
        response = self._client.get_json(self.KERBEROS_KEYTAB)
        response.success = response.status_code == 200

        return response


    def verify_keytab(self, keytab_id=None, name=None):
        data = DataObject()
        data.add_value_string("name", name)

        response = self._client.put_json(f"{self.KERBEROS_KEYTAB}/{keytab_id}", data.data)
        response.success = response.status_code == 200

        return response


class Kerberos11030(Kerberos):

    KERBEROS_CONFIG = ISAM_KERBEROS_CONFIG
    KERBEROS_KEYTAB = ISAM_KERBEROS_KEYTAB

    def __init__(self, base_url, username, password):
        super(Kerberos11030, self).__init__(base_url, username, password)
