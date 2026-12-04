"""
@copyright: IBM
"""

from .web.dscadmin import DSCAdmin
from .web.policyadmin import PolicyAdmin
from .web.reverseproxy import ReverseProxy, ReverseProxy9040, ReverseProxy10020
from .web.runtimecomponent import RuntimeComponent, RuntimeComponent10000
from .web.httptransform import HTTPTransform
from .web.fsso import FSSO
from .web.clientcertmapping import ClientCertMapping
from .web.junctionmapping import JunctionMapping
from .web.urlmapping import URLMapping
from .web.usermapping import UserMapping
from .web.kerberos import Kerberos, Kerberos11030
from .web.passwordstrength import PasswordStrength
from .web.rsa import RSA
from .web.api_access_control import APIAccessControl
from .web.runtimecomponent import RuntimeComponent
from .web.ratelimit import RateLimit
from .web.ltpa import LTPA

class WebSettings(object):
    '''
    Object used to manage WebSEAL configuration endpoints

    '''

    dsc_admin: DSCAdmin
    'Manage the :ref:`Distributed Session Cache`.'
    policy_administration: PolicyAdmin
    'Manage the :ref:`policy server<Policy Administration>`.'
    reverse_proxy: ReverseProxy
    'Create and manage :ref:`WebSEAL<Reverse Proxy>` instances.'
    runtime_component: RuntimeComponent
    'Create and manage the :ref:`user registry and policy server<Runtime Component>` configuration files.'
    http_transform: HTTPTransform
    'Create and manage XSLT and LUA HTTP :ref:`transformation rules<HTTP Transformations>`.'
    fsso: FSSO
    'Create and manage :ref:`Form Single Sign-On` rules.'
    client_cert_mapping: ClientCertMapping
    'Create :ref:`Client X509 Certificate<Client Certificate Mapping>` authentication mapping rules.'
    jct_mapping: JunctionMapping
    'Create :ref:`Junction Mapping` rules.'
    url_mapping: URLMapping
    'Create :ref:`URL Mapping` rules.'
    user_mapping: UserMapping
    'Create :ref:`User Mapping` rules.'
    kerberos: Kerberos
    'Create and manage :ref:`KERBEROS<Kerberos>` federated user registries.'
    password_strength: PasswordStrength
    'Create :ref:`Password Strength Rules`.'
    rsa: RSA
    'Configure :ref:`RSA OTP<RSA Security Token>` integration.'
    api_access_control: APIAccessControl
    'Create and manage :ref:`API Gateway<API Access Control>` integrations.'
    ratelimit: RateLimit
    'Create :ref:`Rate Limiting` rules.'
    ltpa: LTPA
    'Create or import :ref:`LTPA` SSO configuration.'

class WebSettings9020(object):

    def __init__(self, base_url, username, password):
        super(WebSettings9020, self).__init__()
        self.dsc_admin = DSCAdmin(base_url, username, password)
        self.policy_administration = PolicyAdmin(base_url, username, password)
        self.reverse_proxy = ReverseProxy(base_url, username, password)
        self.runtime_component = RuntimeComponent(base_url, username, password)


class WebSettings9021(WebSettings9020):

    def __init__(self, base_url, username, password):
        super(WebSettings9021, self).__init__(base_url, username, password)


class WebSettings9030(WebSettings9021):

    def __init__(self, base_url, username, password):
        super(WebSettings9030, self).__init__(base_url, username, password)


class WebSettings9040(WebSettings9030):

    def __init__(self, base_url, username, password):
        super(WebSettings9040, self).__init__(base_url, username, password)
        self.reverse_proxy = ReverseProxy9040(base_url, username, password)


class WebSettings9050(WebSettings9040):

    def __init__(self, base_url, username, password):
        super(WebSettings9050, self).__init__(base_url, username, password)


class WebSettings9060(WebSettings9050):

    def __init__(self, base_url, username, password):
        super(WebSettings9060, self).__init__(base_url, username, password)


class WebSettings9070(WebSettings9060):

    def __init__(self, base_url, username, password):
        super(WebSettings9070, self).__init__(base_url, username, password)


class WebSettings9071(WebSettings9070):

    def __init__(self, base_url, username, password):
        super(WebSettings9071, self).__init__(base_url, username, password)


class WebSettings9080(WebSettings9071):

    def __init__(self, base_url, username, password):
        super(WebSettings9080, self).__init__(base_url, username, password)


class WebSettings10000(WebSettings9080):

    def __init__(self, base_url, username, password):
        super(WebSettings10000, self).__init__(base_url, username, password)
        self.runtime_component = RuntimeComponent10000(base_url, username, password)
        self.http_transform = HTTPTransform(base_url, username, password)
        self.fsso = FSSO(base_url, username, password)
        self.client_cert_mapping = ClientCertMapping(base_url, username, password)
        self.jct_mapping = JunctionMapping (base_url, username, password)
        self.url_mapping = URLMapping(base_url, username, password)
        self.user_mapping = UserMapping(base_url, username, password)
        self.kerberos = Kerberos(base_url, username, password)
        self.password_strength = PasswordStrength(base_url, username, password)
        self.rsa = RSA(base_url, username, password)
        self.api_access_control = APIAccessControl(base_url, username, password)
        self.ratelimit = RateLimit(base_url, username, password)
        self.ltpa = LTPA(base_url, username, password)

class WebSettings10010(WebSettings10000):

    def __init__(self, base_url, username, password):
        super(WebSettings10010, self).__init__(base_url, username, password)


class WebSettings10020(WebSettings10010):

    def __init__(self, base_url, username, password):
        super(WebSettings10020, self).__init__(base_url, username, password)
        self.reverse_proxy = ReverseProxy10020(base_url, username, password)


class WebSettings10030(WebSettings10020):

    def __init__(self, base_url, username, password):
        super(WebSettings10030, self).__init__(base_url, username, password)


class WebSettings10031(WebSettings10030):

    def __init__(self, base_url, username, password):
        super(WebSettings10031, self).__init__(base_url, username, password)


class WebSettings10040(WebSettings10031):

    def __init__(self, base_url, username, password):
        super(WebSettings10040, self).__init__(base_url, username, password)


class WebSettings10050(WebSettings10040):

    def __init__(self, base_url, username, password):
        super(WebSettings10050, self).__init__(base_url, username, password)

class WebSettings10060(WebSettings10050):

    def __init__(self, base_url, username, password):
        super(WebSettings10060, self).__init__(base_url, username, password)

class WebSettings10070(WebSettings10060):

    def __init__(self, base_url, username, password):
        super(WebSettings10070, self).__init__(base_url, username, password)

class WebSettings10080(WebSettings10070):

    def __init__(self, base_url, username, password):
        super(WebSettings10080, self).__init__(base_url, username, password)

class WebSettings11000(WebSettings10080):

    def __init__(self, base_url, username, password):
        super(WebSettings11000, self).__init__(base_url, username, password)

class WebSettings11010(WebSettings11000):

    def __init__(self, base_url, username, password):
        super(WebSettings11010, self).__init__(base_url, username, password)

class WebSettings11020(WebSettings11010):

    def __init__(self, base_url, username, password):
        super(WebSettings11020, self).__init__(base_url, username, password)

class WebSettings11030(WebSettings11020):

    def __init__(self, base_url, username, password):
        super(WebSettings11030, self).__init__(base_url, username, password)
        self.kerberos = Kerberos11030(base_url, username, password)

class WebSettings11040(WebSettings11030):

    def __init__(self, base_url, username, password):
        super(WebSettings11040, self).__init__(base_url, username, password)
