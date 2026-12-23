#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23cfa685

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Web/Authenticate/OAuth.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.Authenticate.OAuth (the authenticate-oauth package): OAuth 1.0a, for
clients, and for servers that check what they're sent.

    app = newOAuth._replace(
        oauthRequestUri="https://api.example.com/oauth/request_token",
        oauthAuthorizeUri="https://api.example.com/oauth/authorize",
        oauthAccessTokenUri="https://api.example.com/oauth/access_token",
        oauthConsumerKey=b"key",
        oauthConsumerSecret=b"secret",
    )

    @do
    async def main(manager: Manager) -> IO[Unit]:
        temporary = await getTemporaryCredential(app, manager)
        await putStrLn("Go to " + authorizeUrl(app, temporary))
        code = await getLine
        cred = await getAccessToken(app, injectVerifier(code.encode(), temporary), manager)
        req = await signOAuth(app, cred, parseRequest_("https://api.example.com/me"))
        res = await httpLbs(req, manager)
        return print_(res.responseBody)

With credentials that are already known, newCredential(token, secret) and
signOAuth are all that's needed. RSA signatures aren't supported.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #27 (line in Coconut source)

from prelude.base.classes import bind  #29 (line in Coconut source)
from prelude.base.classes import fmap  #29 (line in Coconut source)
from prelude.base.do_notation import do  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.io import asIO  #31 (line in Coconut source)
from prelude.base.types import Either  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.base.types import Unit  #32 (line in Coconut source)
from prelude.base.types import maybe  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Control.Exception import throwIO  #33 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #34 (line in Coconut source)
from prelude.Crypto.Hash import SHA1  #35 (line in Coconut source)
from prelude.Crypto.Hash import SHA256  #35 (line in Coconut source)
from prelude.Crypto.Hash import SHA512  #35 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #35 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #36 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #37 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #38 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #39 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64  #40 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertToBase  #40 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #41 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import getPOSIXTime  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import brConsume  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrl  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import setRequestIgnoreStatus  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import urlEncodedBody  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import _replace_header  #43 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyBS  #55 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import _simplify  #55 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #56 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #56 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #56 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #57 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import SimpleQuery  #58 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseSimpleQuery  #58 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderSimpleQuery  #58 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #58 (line in Coconut source)
from prelude.util import deriving  #59 (line in Coconut source)


# Applications:


class _coconut_union_SignMethod(_coconut.union_base):  #65 (line in Coconut source)
    """
    data SignMethod = PLAINTEXT | HMACSHA1 | HMACSHA256 | HMACSHA512
    -- PLAINTEXT sends the secrets themselves, so it needs https
    """  #69 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PLAINTEXT], _coconut.typing.Type[HMACSHA1], _coconut.typing.Type[HMACSHA256], _coconut.typing.Type[HMACSHA512]], ...]]'  #65 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SignMethod]]'  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        _coconut_union_variants = ('PLAINTEXT', 'HMACSHA1', 'HMACSHA256', 'HMACSHA512')  #65 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SignMethod'))(_coconut_union_SignMethod)  #65 (line in Coconut source)
class PLAINTEXT(_coconut_union_SignMethod, _coconut.collections.namedtuple("PLAINTEXT", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

class HMACSHA1(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA1", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

class HMACSHA256(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA256", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class HMACSHA512(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA512", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)



if TYPE_CHECKING:  #65 (line in Coconut source)
    SignMethod = PLAINTEXT | HMACSHA1 | HMACSHA256 | HMACSHA512  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _coconut_union_SignMethod.__union_variants__ = (PLAINTEXT, HMACSHA1, HMACSHA256, HMACSHA512)  #65 (line in Coconut source)
    _coconut_union_SignMethod.__union__ = _coconut_union_SignMethod  #65 (line in Coconut source)
    SignMethod = _coconut_union_SignMethod  #65 (line in Coconut source)

deriving("Read")(SignMethod)  #76 (line in Coconut source)


class _coconut_union_OAuthVersion(_coconut.union_base):  #79 (line in Coconut source)
    """
    data OAuthVersion = OAuth10 | OAuth10a
    -- OAuth10 has no oauth_verifier
    """  #83 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OAuth10], _coconut.typing.Type[OAuth10a]], ...]]'  #79 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OAuthVersion]]'  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        _coconut_union_variants = ('OAuth10', 'OAuth10a')  #79 (line in Coconut source)
_coconut.class_named(_coconut_py_str('OAuthVersion'))(_coconut_union_OAuthVersion)  #79 (line in Coconut source)
class OAuth10(_coconut_union_OAuthVersion, _coconut.collections.namedtuple("OAuth10", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

class OAuth10a(_coconut_union_OAuthVersion, _coconut.collections.namedtuple("OAuth10a", ()), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ()  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)



if TYPE_CHECKING:  #79 (line in Coconut source)
    OAuthVersion = OAuth10 | OAuth10a  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _coconut_union_OAuthVersion.__union_variants__ = (OAuth10, OAuth10a)  #79 (line in Coconut source)
    _coconut_union_OAuthVersion.__union__ = _coconut_union_OAuthVersion  #79 (line in Coconut source)
    OAuthVersion = _coconut_union_OAuthVersion  #79 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(OAuthVersion)  #88 (line in Coconut source)


class OAuth(_coconut.typing.NamedTuple("OAuth", [("oauthServerName", 'str'), ("oauthRequestUri", 'str'), ("oauthAccessTokenUri", 'str'), ("oauthAuthorizeUri", 'str'), ("oauthSignatureMethod", 'SignMethod'), ("oauthConsumerKey", 'bytes'), ("oauthConsumerSecret", 'bytes'), ("oauthCallback", 'Maybe[bytes]'), ("oauthRealm", 'Maybe[bytes]'), ("oauthVersion", 'OAuthVersion')])):  #91 (line in Coconut source)
    """
    data OAuth = OAuth {oauthServerName :: String, oauthRequestUri :: String, ...}
    -- an application; make one from newOAuth
    """  #106 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('oauthServerName', 'oauthRequestUri', 'oauthAccessTokenUri', 'oauthAuthorizeUri', 'oauthSignatureMethod', 'oauthConsumerKey', 'oauthConsumerSecret', 'oauthCallback', 'oauthRealm', 'oauthVersion')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        oauthServerName: str  #91 (line in Coconut source)
        oauthRequestUri: str  #91 (line in Coconut source)
        oauthAccessTokenUri: str  #91 (line in Coconut source)
        oauthAuthorizeUri: str  #91 (line in Coconut source)
        oauthSignatureMethod: SignMethod  #91 (line in Coconut source)
        oauthConsumerKey: bytes  #91 (line in Coconut source)
        oauthConsumerSecret: bytes  #91 (line in Coconut source)
        oauthCallback: Maybe[bytes]  #91 (line in Coconut source)
        oauthRealm: Maybe[bytes]  #91 (line in Coconut source)
        oauthVersion: OAuthVersion  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oauthServerName, oauthRequestUri, oauthAccessTokenUri, oauthAuthorizeUri, oauthSignatureMethod, oauthConsumerKey, oauthConsumerSecret, oauthCallback, oauthRealm, oauthVersion,) = _coconut.data_field_getters(10)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    def __new__(cls,  #91 (line in Coconut source)
        oauthServerName: str="",  #92 (line in Coconut source)
        oauthRequestUri: str="",  #93 (line in Coconut source)
        oauthAccessTokenUri: str="",  #94 (line in Coconut source)
        oauthAuthorizeUri: str="",  #95 (line in Coconut source)
        oauthSignatureMethod: SignMethod=HMACSHA1(),  #96 (line in Coconut source)
        oauthConsumerKey: bytes=b"",  #97 (line in Coconut source)
        oauthConsumerSecret: bytes=b"",  #98 (line in Coconut source)
        oauthCallback: Maybe[bytes]=nothing,  #99 (line in Coconut source)
        oauthRealm: Maybe[bytes]=nothing,  #100 (line in Coconut source)
        oauthVersion: OAuthVersion=OAuth10a()):  #101 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (oauthServerName, oauthRequestUri, oauthAccessTokenUri, oauthAuthorizeUri, oauthSignatureMethod, oauthConsumerKey, oauthConsumerSecret, oauthCallback, oauthRealm, oauthVersion))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #91 (line in Coconut source)
        _field_defaults = {"oauthServerName": __new__.__defaults__[0], "oauthRequestUri": __new__.__defaults__[1], "oauthAccessTokenUri": __new__.__defaults__[2], "oauthAuthorizeUri": __new__.__defaults__[3], "oauthSignatureMethod": __new__.__defaults__[4], "oauthConsumerKey": __new__.__defaults__[5], "oauthConsumerSecret": __new__.__defaults__[6], "oauthCallback": __new__.__defaults__[7], "oauthRealm": __new__.__defaults__[8], "oauthVersion": __new__.__defaults__[9]}  #91 (line in Coconut source)
    __record_syntax__ = True  #107 (line in Coconut source)

    @staticmethod  #109 (line in Coconut source)
    def __def__() -> OAuth:  #110 (line in Coconut source)
        return newOAuth  #110 (line in Coconut source)


#: newOAuth :: OAuth
#: -- set at least oauthConsumerKey and oauthConsumerSecret, which come from
#: --  the service

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oauthServerName', 'oauthRequestUri', 'oauthAccessTokenUri', 'oauthAuthorizeUri', 'oauthSignatureMethod', 'oauthConsumerKey', 'oauthConsumerSecret', 'oauthCallback', 'oauthRealm', 'oauthVersion'))  #110 (line in Coconut source)

newOAuth: OAuth = OAuth()  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)


class OAuthException(Exception):  #119 (line in Coconut source)
    """
    newtype OAuthException = OAuthException String
    """  #122 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #124 (line in Coconut source)
        return (isinstance)(other, OAuthException) and self.args == other.args  #124 (line in Coconut source)


    def __hash__(self) -> int:  #126 (line in Coconut source)
        return hash(self.args)  #126 (line in Coconut source)


# Credentials:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #126 (line in Coconut source)

class Credential(_coconut.typing.NamedTuple("Credential", [("unCredential", 'SimpleQuery')])):  #132 (line in Coconut source)
    """
    newtype Credential = Credential {unCredential :: [(ByteString, ByteString)]}
    -- a token and its secret, and other parameters
    """  #136 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('unCredential',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        unCredential: SimpleQuery  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unCredential,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    __record_syntax__ = True  #137 (line in Coconut source)


#: emptyCredential :: Credential
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unCredential',))  #137 (line in Coconut source)

emptyCredential: Credential = Credential([])  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


def newCredential(token: bytes, secret: bytes) -> Credential:  #144 (line in Coconut source)
    """
    newCredential :: ByteString -> ByteString -> Credential
    """  #147 (line in Coconut source)
    return Credential([(b"oauth_token", token), (b"oauth_token_secret", secret)])  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCredential)  #144 (line in Coconut source)


def insert(name: bytes, value: bytes, cred: Credential) -> Credential:  #151 (line in Coconut source)
    """
    insert :: ByteString -> ByteString -> Credential -> Credential
    """  #154 (line in Coconut source)
    return Credential([(name, value), *delete(name, cred).unCredential])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #151 (line in Coconut source)


def inserts(params: SimpleQuery, cred: Credential) -> Credential:  #158 (line in Coconut source)
    """
    inserts :: [(ByteString, ByteString)] -> Credential -> Credential
    """  #161 (line in Coconut source)
    return reduce(lambda so_far, param: insert(*param, so_far), params[::-1], cred)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inserts)  #158 (line in Coconut source)


def delete(name: bytes, cred: Credential) -> Credential:  #165 (line in Coconut source)
    """
    delete :: ByteString -> Credential -> Credential
    """  #168 (line in Coconut source)
    return Credential([(key, value) for key, value in cred.unCredential if key != name])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def injectVerifier(verifier: bytes, cred: Credential) -> Credential:  #172 (line in Coconut source)
    """
    injectVerifier :: ByteString -> Credential -> Credential
    -- with what the service gave the user, for getAccessToken
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(insert)(b"oauth_verifier", verifier, cred)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(injectVerifier)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _get(name: bytes, cred: Credential) -> bytes:  #180 (line in Coconut source)
    return _coconut_tail_call_of(dict(cred.unCredential[::-1]).get)(name, b"")  #180 (line in Coconut source)


# Signing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #180 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def paramEncode(s: bytes) -> bytes:  #186 (line in Coconut source)
    """
    paramEncode :: ByteString -> ByteString
    -- percent-encodes everything but letters, digits, and -._~
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(urlEncode)(True, s)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paramEncode)  #186 (line in Coconut source)


def _is_form(headers: _coconut.typing.Sequence[Header]) -> bool:  #194 (line in Coconut source)
    return any(  #194 (line in Coconut source)
        (name == hContentType and value == b"application/x-www-form-urlencoded" for name, value in headers))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_form)  #194 (line in Coconut source)


@do  #199 (line in Coconut source)
async def _load_body(req: Request) -> IO[bytes]:  #200 (line in Coconut source)
    """The whole body, even if it's one that would be streamed."""  #201 (line in Coconut source)
    _coconut_case_match_to_0 = _simplify(req.requestBody)  #202 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #203 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #203 (line in Coconut source)
        contents = _coconut_sentinel  #203 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #203 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #203 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[0]  #203 (line in Coconut source)
            _coconut_case_match_check_0 = True  #203 (line in Coconut source)
    if _coconut_case_match_check_0:  #203 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #203 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #203 (line in Coconut source)
        return IO.__pure__(contents)  #204 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #205 (line in Coconut source)
            _coconut_match_set_name_gives_popper = _coconut_sentinel  #205 (line in Coconut source)
            gives_popper = _coconut_sentinel  #205 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #205 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #205 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #205 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #205 (line in Coconut source)
                    _coconut_match_set_name_gives_popper = _coconut_match_temp_2[1]  #205 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #205 (line in Coconut source)
        if _coconut_case_match_check_0:  #205 (line in Coconut source)
            gives_popper = _coconut_match_set_name_gives_popper  #205 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #205 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, gives_popper)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #205 (line in Coconut source)
            return asIO(gives_popper(lambda popper: (fmap)(b"".join, brConsume(popper))))  #206 (line in Coconut source)


#: what's in a credential that's never sent or signed
    if _coconut_case_match_check_0 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #202 (line in Coconut source)
                _coconut.match_already_handled()  #202 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #202 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #202 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(_coconut_case_match_to_0)[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #202 (line in Coconut source)
                    _coconut.match_already_handled()  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #202 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #202 (line in Coconut source)
            else:  #202 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #202 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_body)  #199 (line in Coconut source)


_SECRET = frozenset({b"realm", b"oauth_token_secret"})  #210 (line in Coconut source)


def _public(params: SimpleQuery) -> SimpleQuery:  #213 (line in Coconut source)
    return [(name, value) for name, value in params if name not in _SECRET]  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public)  #213 (line in Coconut source)


def _base_string(cred: Credential, req: Request, body: bytes) -> bytes:  #216 (line in Coconut source)
    """What's signed: the method, the URL, and every parameter, in order."""  #217 (line in Coconut source)
    _coconut_where_scheme_0, _coconut_where_usual_port_0 = (b"https", 443) if req.secure else (b"http", 80)  #219 (line in Coconut source)
    _coconut_where_port_0 = b"" if req.port == _coconut_where_usual_port_0 else b":%d" % req.port  #220 (line in Coconut source)
    _coconut_where_url_0 = b"%b://%b%b%b" % (_coconut_where_scheme_0, req.host.lower(), _coconut_where_port_0, req.path)  #221 (line in Coconut source)
    _coconut_where_form_0 = parseSimpleQuery(body) if _is_form(req.requestHeaders) else []  #222 (line in Coconut source)
    _coconut_where_everything_0 = [*parseSimpleQuery(req.queryString), *_coconut_where_form_0, *_public(cred.unCredential)]  #223 (line in Coconut source)
    _coconut_where_params_0 = sorted(((paramEncode(name), paramEncode(value)) for name, value in _coconut_where_everything_0))  #224 (line in Coconut source)


    return b"&".join(map(paramEncode, (req.method.upper(), _coconut_where_url_0, b"&".join((b"%b=%b" % param for param in _coconut_where_params_0)))))  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base_string)  #216 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    def _algorithm(how: SignMethod) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Optional[HashAlgorithm]]):  #227 (line in Coconut source)
        """The name of a way to sign, and the hash that it uses."""  #227 (line in Coconut source)

        if _coconut.isinstance(how, PLAINTEXT):  #230 (line in Coconut source)
            return (b"PLAINTEXT", None)  #230 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA1):  #231 (line in Coconut source)
            return (b"HMAC-SHA1", SHA1())  #231 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA256):  #232 (line in Coconut source)
            return (b"HMAC-SHA256", SHA256())  #232 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA512):  #233 (line in Coconut source)
            return (b"HMAC-SHA512", SHA512())  #233 (line in Coconut source)


        raise _coconut.NotImplementedError  #227 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(how: SignMethod) -> None:  #227 (line in Coconut source)
        if _coconut.isinstance(how, PLAINTEXT) or _coconut.isinstance(how, HMACSHA1) or _coconut.isinstance(how, HMACSHA256) or _coconut.isinstance(how, HMACSHA512):  #227 (line in Coconut source)
            pass  #227 (line in Coconut source)
        else:  #227 (line in Coconut source)
            _coconut.match_must_be_total(how)  #227 (line in Coconut source)

else:  #227 (line in Coconut source)
    @_coconut_match_params('1 how', {"how": 'SignMethod', "return": '(_coconut.typing.Tuple[bytes, _coconut.typing.Optional[HashAlgorithm]])'})  #227 (line in Coconut source)
    def _algorithm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """The name of a way to sign, and the hash that it uses."""  #227 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        if not _coconut_match_check_0:  #230 (line in Coconut source)
            if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PLAINTEXT):  #230 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PLAINTEXT and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, PLAINTEXT, 'PLAINTEXT', 0)  #230 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_0 = True  #230 (line in Coconut source)
            if _coconut_match_check_0:  #230 (line in Coconut source)

                return (b"PLAINTEXT", None)  #230 (line in Coconut source)

        if not _coconut_match_check_0:  #231 (line in Coconut source)
            if _coconut_match_args_len == 1:  #231 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, HMACSHA1):  #231 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is HMACSHA1 and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, HMACSHA1, 'HMACSHA1', 0)  #231 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_0 = True  #231 (line in Coconut source)
            if _coconut_match_check_0:  #231 (line in Coconut source)

                return (b"HMAC-SHA1", SHA1())  #231 (line in Coconut source)

        if not _coconut_match_check_0:  #232 (line in Coconut source)
            if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, HMACSHA256):  #232 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is HMACSHA256 and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, HMACSHA256, 'HMACSHA256', 0)  #232 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_0 = True  #232 (line in Coconut source)
            if _coconut_match_check_0:  #232 (line in Coconut source)

                return (b"HMAC-SHA256", SHA256())  #232 (line in Coconut source)

        if not _coconut_match_check_0:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, HMACSHA512):  #233 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is HMACSHA512 and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, HMACSHA512, 'HMACSHA512', 0)  #233 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_0 = True  #233 (line in Coconut source)
            if _coconut_match_check_0:  #233 (line in Coconut source)

                return (b"HMAC-SHA512", SHA512())  #233 (line in Coconut source)



        if _coconut_match_check_0 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _algorithm:', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)




@_coconut_tco  #236 (line in Coconut source)
def genSign(app: OAuth, cred: Credential, req: Request) -> IO[bytes]:  #236 (line in Coconut source)
    """
    genSign :: MonadIO m => OAuth -> Credential -> Request -> m ByteString
    -- the signature of a request
    """  #240 (line in Coconut source)
    _coconut_where_key_0 = b"&".join(map(paramEncode, (app.oauthConsumerSecret, _get(b"oauth_token_secret", cred))))  #244 (line in Coconut source)
    _coconut_where__name_0, _coconut_where_hashed_0 = _algorithm(app.oauthSignatureMethod)  #245 (line in Coconut source)


    if _coconut_where_hashed_0 is None:  #241 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(_coconut_where_key_0)  #241 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #241 (line in Coconut source)
        lambda body: convertToBase(Base64(), hmac(_coconut_where_hashed_0, _coconut_where_key_0, _base_string(cred, req, body))),  #242 (line in Coconut source)
        _load_body(req))  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genSign)  #236 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _with_app(app: OAuth, cred: Credential) -> Credential:  #248 (line in Coconut source)
    return _coconut_tail_call_of(inserts)([  #248 (line in Coconut source)
        (b"oauth_signature_method", _algorithm(app.oauthSignatureMethod)[0]),  #249 (line in Coconut source)
        (b"oauth_consumer_key", app.oauthConsumerKey),  #250 (line in Coconut source)
        (b"oauth_version", b"1.0")],  #251 (line in Coconut source)
        cred)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_app)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _body_hash(req: Request) -> IO[bytes]:  #255 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda body: convertToBase(Base64(), hashWith(SHA1(), body)), _load_body(req))  #256 (line in Coconut source)


#: how to put a signed credential in a request, given what goes before it in
#:  the header
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_hash)  #255 (line in Coconut source)


if TYPE_CHECKING:  #261 (line in Coconut source)
    _AddAuth = _coconut.TypeAliasType("_AddAuth", '_coconut.typing.Callable[[bytes, Credential, Request], Request]')  # type: _coconut.typing.TypeAlias  #261 (line in Coconut source)
else:  #261 (line in Coconut source)
    _AddAuth = _coconut_type_alias('_AddAuth', '_coconut.typing.Callable[[bytes, Credential, Request], Request]', _coconut.globals())  #261 (line in Coconut source)



@_coconut_tco  #264 (line in Coconut source)
def _add_auth_header(prefix: bytes, cred: Credential, req: Request) -> Request:  #264 (line in Coconut source)
    return _coconut_tail_call_of(_replace_header)(  #264 (line in Coconut source)
        hAuthorization,  #265 (line in Coconut source)
        prefix + b",".join((b'%b="%b"' % (paramEncode(k), paramEncode(v)) for k, v in _public(cred.unCredential))),  #266 (line in Coconut source)
        req)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_auth_header)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def addAuthBody(_: T.Any, cred: Credential, req: Request) -> Request:  #271 (line in Coconut source)
    """
    addAuthBody :: a -> Credential -> Request -> Request
    -- puts the credential in a form, rather than in a header, for
    --  accessTokenAddAuth
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodedBody)(_public(cred.unCredential), req)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAuthBody)  #271 (line in Coconut source)


@do  #280 (line in Coconut source)
async def _sign(app: OAuth, cred: Credential, with_hash: bool, add_auth: _AddAuth, req: Request) -> IO[Request]:  #281 (line in Coconut source)
    nonce = await getRandomBytes(16)  #282 (line in Coconut source)
    seconds = await getPOSIXTime  #283 (line in Coconut source)
# (https://oauth.googlecode.com/svn/spec/ext/body_hash/1.0/oauth-bodyhash.html, for bodies that aren't forms)
    hashes: SimpleQuery = (  #285 (line in Coconut source)
        [(b"oauth_body_hash", await _body_hash(req)),] if with_hash and not _is_form(req.requestHeaders) else [])  #286 (line in Coconut source)
    token = inserts([  #288 (line in Coconut source)
        *hashes,  #289 (line in Coconut source)
        (b"oauth_nonce", nonce.hex().encode()),  #290 (line in Coconut source)
        (b"oauth_timestamp", b"%d" % int(nominalDiffTimeToSeconds(seconds)))],  #291 (line in Coconut source)
        _with_app(app, cred))  #292 (line in Coconut source)
    signature = await genSign(app, token, req)  #293 (line in Coconut source)
    prefix = maybe(b"OAuth ", lambda realm: b'OAuth realm="%b",' % realm, app.oauthRealm)  #294 (line in Coconut source)
    return IO.__pure__(add_auth(prefix, insert(b"oauth_signature", signature, token), req))  #295 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #280 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def signOAuth(app: OAuth, cred: Credential, req: Request) -> IO[Request]:  #298 (line in Coconut source)
    """
    signOAuth :: MonadIO m => OAuth -> Credential -> Request -> m Request
    -- the request, with a header that shows it comes from the application,
    --  on behalf of the user whose credential it is
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_sign)(app, cred, True, _add_auth_header, req)  #304 (line in Coconut source)


# Checking signatures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signOAuth)  #298 (line in Coconut source)


def _parse_auth(header: bytes) -> SimpleQuery:  #310 (line in Coconut source)
    """The parameters of a header, decoded."""  #311 (line in Coconut source)
    return [  #312 (line in Coconut source)
        (name.strip(), parseSimpleQuery(b"x=" + value.strip().strip(b'"').replace(b"+", b"%2B"))[0][1])  #313 (line in Coconut source)
        for name, _eq, value in (part.partition(b"=") for part in header[len(b"OAuth "):].split(b",") if part.strip())]  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_auth)  #310 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _checked(ok: bool, what: str) -> ExceptT[OAuthException, IO, Unit]:  #318 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(IO.__pure__(Right(()) if ok else Left(OAuthException(what))))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #318 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def checkOAuth(app: OAuth, cred: Credential, req: Request) -> ExceptT[OAuthException, IO, Request]:  #322 (line in Coconut source)
    """
    checkOAuth :: MonadIO m => OAuth -> Credential -> Request -> ExceptT OAuthException m Request
    -- whether a request was signed with the application's secret and the
    --  credential's, in its header or its form. (It's still up to the server
    --  to check that the oauth_timestamp is recent, and the oauth_nonce new.)
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(_check(app, cred, req))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkOAuth)  #322 (line in Coconut source)


@do  #332 (line in Coconut source)
async def _check(app: OAuth, cred: Credential, req: Request) -> IO[Either[OAuthException, Request]]:  #333 (line in Coconut source)
    body = await _load_body(req)  #334 (line in Coconut source)
    headers = [value for name, value in req.requestHeaders if name == hAuthorization and value.startswith(b"OAuth ")]  #335 (line in Coconut source)
    form = parseSimpleQuery(body) if _is_form(req.requestHeaders) else []  #336 (line in Coconut source)
    sent = dict(_parse_auth(headers[0]) if headers else form)  #337 (line in Coconut source)
# (what's in a form is signed as part of that)
    ours = {name for name, _value in cred.unCredential}  #339 (line in Coconut source)
    params = [(k, v) for k, v in sent.items() if k not in {b"realm", b"oauth_signature", *ours}] if headers else []  #340 (line in Coconut source)
    unsigned = renderSimpleQuery(False, [(k, v) for k, v in form if k != b"oauth_signature"])  #341 (line in Coconut source)
# (a credential's token can be in both a form and the credential, but it was only signed once)
    known = _with_app(app, inserts(params, cred)) if headers else Credential([  #343 (line in Coconut source)
        (b"oauth_token_secret", _get(b"oauth_token_secret", cred)),])  #344 (line in Coconut source)
    signature = await genSign(app, known, req if headers else req._replace(requestBody=RequestBodyBS(unsigned)))  #346 (line in Coconut source)
    actual_hash = await _body_hash(req)  #347 (line in Coconut source)
    result: Either[OAuthException, Request] = (  #348 (line in Coconut source)
        Left(OAuthException("oauth_signature parameter not found")) if b"oauth_signature" not in sent  #349 (line in Coconut source)
        else Left(OAuthException("Failed test of oauth_body_hash"))  #350 (line in Coconut source)
        if not constEq(sent.get(b"oauth_body_hash", actual_hash), actual_hash)  #351 (line in Coconut source)
        else Left(OAuthException("Failed test of oauth_signature"))  #352 (line in Coconut source)
        if not constEq(sent[b"oauth_signature"], signature)  #353 (line in Coconut source)
        else Right(req))  #354 (line in Coconut source)
    return IO.__pure__(result)  #356 (line in Coconut source)


# Getting credentials:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #332 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def addScope(scope: bytes, req: Request) -> Request:  #362 (line in Coconut source)
    """
    addScope :: ByteString -> Request -> Request
    """  #365 (line in Coconut source)
    if scope:  #366 (line in Coconut source)
        return _coconut_tail_call_of(urlEncodedBody)([(b"scope", scope),], req)  #366 (line in Coconut source)
    return req  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addScope)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def addMaybeProxy(proxy: Maybe[Proxy], req: Request) -> Request:  #369 (line in Coconut source)
    """
    addMaybeProxy :: Maybe Proxy -> Request -> Request
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=proxy)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMaybeProxy)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def _credential_from(res: Response[bytes]) -> Either[Response[bytes], Credential]:  #376 (line in Coconut source)
    if res.responseStatus == status200:  #377 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Credential(parseSimpleQuery(res.responseBody)))  #377 (line in Coconut source)
    return _coconut_tail_call_of(Left)(res)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_credential_from)  #376 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _or_throw(what: str, result: Either[Response[bytes], Credential]) -> IO[Credential]:  #380 (line in Coconut source)
    _coconut_case_match_to_1 = result  #381 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #382 (line in Coconut source)
    if TYPE_CHECKING:  #382 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #382 (line in Coconut source)
        _coconut_match_set_name_cred = _coconut_sentinel  #382 (line in Coconut source)
        cred = _coconut_sentinel  #382 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #382 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #382 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #382 (line in Coconut source)
            _coconut_match_set_name_cred = _coconut_match_temp_11[0]  #382 (line in Coconut source)
            _coconut_case_match_check_1 = True  #382 (line in Coconut source)
    if _coconut_case_match_check_1:  #382 (line in Coconut source)
        cred = _coconut_match_set_name_cred  #382 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #382 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(cred)  #382 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #383 (line in Coconut source)
        if TYPE_CHECKING:  #383 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #383 (line in Coconut source)
            _coconut_match_set_name_res = _coconut_sentinel  #383 (line in Coconut source)
            res = _coconut_sentinel  #383 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #383 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #383 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #383 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_12[0]  #383 (line in Coconut source)
                _coconut_case_match_check_1 = True  #383 (line in Coconut source)
        if _coconut_case_match_check_1:  #383 (line in Coconut source)
            res = _coconut_match_set_name_res  #383 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #383 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(OAuthException(f"{what} Failed: {res.responseBody.decode('utf-8', 'replace')}"))  #383 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #381 (line in Coconut source)
        if TYPE_CHECKING:  #381 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #381 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #381 (line in Coconut source)
                _coconut.match_already_handled()  #381 (line in Coconut source)
            else:  #381 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #381 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #381 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_1)  #381 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_throw)  #380 (line in Coconut source)


@do  #386 (line in Coconut source)
async def _post(url: str, hook: _coconut.typing.Callable[[Request], Request], sign: _coconut.typing.Callable[[Request], IO[Request]], manager: Manager) -> IO[T.Any]:  #387 (line in Coconut source)
    req = await asIO(parseUrl(url))  #388 (line in Coconut source)
    signed = await sign(hook(setRequestIgnoreStatus(req)._replace(method=b"POST")))  #389 (line in Coconut source)
    return (fmap)(_credential_from, httpLbs(signed, manager))  #390 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_post)  #386 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def getTemporaryCredential_(hook: _coconut.typing.Callable[[Request], Request], app: OAuth, manager: Manager) -> IO[Credential]:  #393 (line in Coconut source)
    """
    getTemporaryCredential' :: MonadIO m => (Request -> Request) -> OAuth -> Manager -> m Credential
    -- given what else to do to the request
    """  #397 (line in Coconut source)
    _coconut_where_cred_0 = maybe(  #399 (line in Coconut source)
        emptyCredential, lambda callback: insert(b"oauth_callback", callback, emptyCredential), app.oauthCallback)  #400 (line in Coconut source)

    @_coconut_tco  #403 (line in Coconut source)
    def _coconut_where_sign_0(req: Request) -> IO[Request]:  #403 (line in Coconut source)
        return _coconut_tail_call_of(_sign)(app, _coconut_where_cred_0, False, _add_auth_header, req)  #403 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_sign_0, None, lambda: {"Request": lambda: Request, "IO": lambda: IO})  #403 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_post(app.oauthRequestUri, hook, _coconut_where_sign_0, manager), _coconut_partial(_or_throw, "Gaining OAuth Temporary Credential"))  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredential_)  #393 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def getTemporaryCredential(app: OAuth, manager: Manager) -> IO[Credential]:  #406 (line in Coconut source)
    """
    getTemporaryCredential :: MonadIO m => OAuth -> Manager -> m Credential
    -- what authorizeUrl needs
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(ident, app, manager)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredential)  #406 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def getTemporaryCredentialWithScope(scope: bytes, app: OAuth, manager: Manager) -> IO[Credential]:  #414 (line in Coconut source)
    """
    getTemporaryCredentialWithScope :: MonadIO m => ByteString -> OAuth -> Manager -> m Credential
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(_coconut_partial(addScope, scope), app, manager)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredentialWithScope)  #414 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def getTemporaryCredentialProxy(proxy: Maybe[Proxy], app: OAuth, manager: Manager) -> IO[Credential]:  #421 (line in Coconut source)
    """
    getTemporaryCredentialProxy :: MonadIO m => Maybe Proxy -> OAuth -> Manager -> m Credential
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(_coconut_partial(addMaybeProxy, proxy), app, manager)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredentialProxy)  #421 (line in Coconut source)


def authorizeUrl_(params: _coconut.typing.Callable[[OAuth, Credential], SimpleQuery], app: OAuth, cred: Credential) -> str:  #428 (line in Coconut source)
    """
    authorizeUrl' :: (OAuth -> Credential -> SimpleQuery) -> OAuth -> Credential -> String
    -- with other parameters than the application's key
    """  #432 (line in Coconut source)
    _coconut_where_callback_0 = maybe([], lambda uri: [(b"oauth_callback", uri),], app.oauthCallback)  #434 (line in Coconut source)
    _coconut_where_token_0 = (b"oauth_token", _get(b"oauth_token", cred))  #435 (line in Coconut source)


    return app.oauthAuthorizeUri + renderSimpleQuery(True, [*_coconut_where_callback_0, _coconut_where_token_0, *params(app, cred)]).decode()  #433 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(authorizeUrl_)  #428 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def authorizeUrl(app: OAuth, cred: Credential) -> str:  #438 (line in Coconut source)
    """
    authorizeUrl :: OAuth -> Credential -> String
    -- where the user goes to let the application in, given a temporary
    --  credential. The service then gives them a verifier.
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(authorizeUrl_)(lambda app_, _cred: [(b"oauth_consumer_key", app_.oauthConsumerKey),], app, cred)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(authorizeUrl)  #438 (line in Coconut source)


class AccessTokenRequest(_coconut.typing.NamedTuple("AccessTokenRequest", [("accessTokenAddAuth", '_AddAuth'), ("accessTokenRequestHook", '_coconut.typing.Callable[[Request], Request]'), ("accessTokenOAuth", 'OAuth'), ("accessTokenTemporaryCredential", 'Credential'), ("accessTokenManager", 'Manager')])):  #447 (line in Coconut source)
    """
    data AccessTokenRequest = AccessTokenRequest {accessTokenAddAuth :: ByteString -> Credential -> Request -> Request, ...}
    """  #456 (line in Coconut source)


    __slots__ = ()  #447 (line in Coconut source)
    _coconut_is_data = True  #447 (line in Coconut source)
    __match_args__ = ('accessTokenAddAuth', 'accessTokenRequestHook', 'accessTokenOAuth', 'accessTokenTemporaryCredential', 'accessTokenManager')  #447 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #447 (line in Coconut source)
    def __eq__(self, other):  #447 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #447 (line in Coconut source)
    def __hash__(self):  #447 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #447 (line in Coconut source)
    if not TYPE_CHECKING:  #447 (line in Coconut source)
        accessTokenAddAuth: _AddAuth  #447 (line in Coconut source)
        accessTokenRequestHook: _coconut.typing.Callable[[Request], Request]  #447 (line in Coconut source)
        accessTokenOAuth: OAuth  #447 (line in Coconut source)
        accessTokenTemporaryCredential: Credential  #447 (line in Coconut source)
        accessTokenManager: Manager  #447 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #447 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #447 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #447 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #447 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #447 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accessTokenAddAuth, accessTokenRequestHook, accessTokenOAuth, accessTokenTemporaryCredential, accessTokenManager,) = _coconut.data_field_getters(5)  #447 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #447 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accessTokenAddAuth', 'accessTokenRequestHook', 'accessTokenOAuth', 'accessTokenTemporaryCredential', 'accessTokenManager'))  #447 (line in Coconut source)

def defaultAccessTokenRequest(app: OAuth, cred: Credential, manager: Manager) -> AccessTokenRequest:  #459 (line in Coconut source)
    """
    defaultAccessTokenRequest :: OAuth -> Credential -> Manager -> AccessTokenRequest
    """  #462 (line in Coconut source)
    return AccessTokenRequest(_add_auth_header, ident, app, cred, manager)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultAccessTokenRequest)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def getAccessTokenWith(params: AccessTokenRequest) -> IO[Either[Response[bytes], Credential]]:  #466 (line in Coconut source)
    """
    getAccessTokenWith :: MonadIO m => AccessTokenRequest -> m (Either (Response ByteString) Credential)
    -- or the response, if it wasn't a success
    """  #470 (line in Coconut source)
    _coconut_where_app_0 = params.accessTokenOAuth  #472 (line in Coconut source)
    _coconut_where_given_0 = params.accessTokenTemporaryCredential  #473 (line in Coconut source)
    _coconut_where_cred_1 = delete(b"oauth_verifier", _coconut_where_given_0) if _coconut_where_app_0.oauthVersion == OAuth10() else _coconut_where_given_0  #474 (line in Coconut source)

    @_coconut_tco  #476 (line in Coconut source)
    def _coconut_where_sign_1(req: Request) -> IO[Request]:  #476 (line in Coconut source)
        return _coconut_tail_call_of(_sign)(_coconut_where_app_0, _coconut_where_cred_1, False, params.accessTokenAddAuth, req)  #476 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_sign_1, None, lambda: {"Request": lambda: Request, "IO": lambda: IO})  #476 (line in Coconut source)


    return _coconut_tail_call_of(_post)(_coconut_where_app_0.oauthAccessTokenUri, params.accessTokenRequestHook, _coconut_where_sign_1, params.accessTokenManager)  #471 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTokenWith)  #466 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def getAccessToken_(hook: _coconut.typing.Callable[[Request], Request], app: OAuth, cred: Credential, manager: Manager) -> IO[Credential]:  #479 (line in Coconut source)
    """
    getAccessToken' :: MonadIO m => (Request -> Request) -> OAuth -> Credential -> Manager -> m Credential
    """  #482 (line in Coconut source)
    _coconut_where_params_1 = defaultAccessTokenRequest(app, cred, manager)._replace(accessTokenRequestHook=hook)  #484 (line in Coconut source)


    return _coconut_tail_call_of((bind))(getAccessTokenWith(_coconut_where_params_1), _coconut_partial(_or_throw, "Gaining OAuth Token Credential"))  #483 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessToken_)  #479 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def getAccessToken(app: OAuth, cred: Credential, manager: Manager) -> IO[Credential]:  #487 (line in Coconut source)
    """
    getAccessToken :: MonadIO m => OAuth -> Credential -> Manager -> m Credential
    -- the credential to sign requests with, given the temporary one with the
    --  user's verifier
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(getAccessToken_)(ident, app, cred, manager)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessToken)  #487 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def getAccessTokenProxy(proxy: Maybe[Proxy], app: OAuth, cred: Credential, manager: Manager) -> IO[Credential]:  #496 (line in Coconut source)
    """
    getAccessTokenProxy :: MonadIO m => Maybe Proxy -> OAuth -> Credential -> Manager -> m Credential
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(getAccessToken_)(_coconut_partial(addMaybeProxy, proxy), app, cred, manager)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTokenProxy)  #496 (line in Coconut source)


getTokenCredential = getAccessToken  #503 (line in Coconut source)
getTokenCredentialProxy = getAccessTokenProxy  #504 (line in Coconut source)


__all__ = [  #507 (line in Coconut source)
    "signOAuth",  #508 (line in Coconut source)
    "SignMethod",  #509 (line in Coconut source)
    "OAuthVersion",  #510 (line in Coconut source)
    "OAuth",  #511 (line in Coconut source)
    "newOAuth",  #512 (line in Coconut source)
    "OAuthException",  #513 (line in Coconut source)
    "Credential",  #514 (line in Coconut source)
    "emptyCredential",  #515 (line in Coconut source)
    "newCredential",  #516 (line in Coconut source)
    "insert",  #517 (line in Coconut source)
    "inserts",  #518 (line in Coconut source)
    "delete",  #519 (line in Coconut source)
    "injectVerifier",  #520 (line in Coconut source)
    "paramEncode",  #521 (line in Coconut source)
    "genSign",  #522 (line in Coconut source)
    "addAuthBody",  #523 (line in Coconut source)
    "checkOAuth",  #524 (line in Coconut source)
    "addScope",  #525 (line in Coconut source)
    "addMaybeProxy",  #526 (line in Coconut source)
    "getTemporaryCredential_",  #527 (line in Coconut source)
    "getTemporaryCredential",  #528 (line in Coconut source)
    "getTemporaryCredentialWithScope",  #529 (line in Coconut source)
    "getTemporaryCredentialProxy",  #530 (line in Coconut source)
    "authorizeUrl_",  #531 (line in Coconut source)
    "authorizeUrl",  #532 (line in Coconut source)
    "AccessTokenRequest",  #533 (line in Coconut source)
    "defaultAccessTokenRequest",  #534 (line in Coconut source)
    "getAccessTokenWith",  #535 (line in Coconut source)
    "getAccessToken_",  #536 (line in Coconut source)
    "getAccessToken",  #537 (line in Coconut source)
    "getAccessTokenProxy",  #538 (line in Coconut source)
    "getTokenCredential",  #539 (line in Coconut source)
    "getTokenCredentialProxy"]  #540 (line in Coconut source)
