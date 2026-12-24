#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa13607fe

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.base.deriving import Bounded  #30 (line in Coconut source)
from prelude.base.deriving import deriving  #30 (line in Coconut source)
from prelude.base.deriving import Enum  #30 (line in Coconut source)
from prelude.base.deriving import Ord  #30 (line in Coconut source)
from prelude.base.deriving import Read  #30 (line in Coconut source)
from prelude.base.do_notation import do  #31 (line in Coconut source)
from prelude.base.io import IO  #32 (line in Coconut source)
from prelude.base.io import asIO  #32 (line in Coconut source)
from prelude.base.types import Either  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.types import Unit  #33 (line in Coconut source)
from prelude.base.types import maybe  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.Control.Exception import throwIO  #34 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #35 (line in Coconut source)
from prelude.Crypto.Hash import SHA1  #36 (line in Coconut source)
from prelude.Crypto.Hash import SHA256  #36 (line in Coconut source)
from prelude.Crypto.Hash import SHA512  #36 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #36 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #37 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #38 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #39 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #40 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64  #41 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertToBase  #41 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #42 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import getPOSIXTime  #43 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import brConsume  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrl  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import setRequestIgnoreStatus  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import urlEncodedBody  #44 (line in Coconut source)
from prelude.Network.HTTP.Client import _replace_header  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyBS  #56 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import _simplify  #56 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #57 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #57 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #57 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #58 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import SimpleQuery  #59 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseSimpleQuery  #59 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderSimpleQuery  #59 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #59 (line in Coconut source)


# Applications:


@deriving(Read)  #65 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SignMethod'))  #66 (line in Coconut source)
class _coconut_union_SignMethod(_coconut.union_base):  #66 (line in Coconut source)
    """
    data SignMethod = PLAINTEXT | HMACSHA1 | HMACSHA256 | HMACSHA512
    -- PLAINTEXT sends the secrets themselves, so it needs https
    """  #70 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PLAINTEXT], _coconut.typing.Type[HMACSHA1], _coconut.typing.Type[HMACSHA256], _coconut.typing.Type[HMACSHA512]], ...]]'  #66 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SignMethod]]'  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        _coconut_union_variants = ('PLAINTEXT', 'HMACSHA1', 'HMACSHA256', 'HMACSHA512')  #66 (line in Coconut source)
class PLAINTEXT(_coconut_union_SignMethod, _coconut.collections.namedtuple("PLAINTEXT", ()), _coconut.union_variant):  #71 (line in Coconut source)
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

class HMACSHA1(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA1", ()), _coconut.union_variant):  #72 (line in Coconut source)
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

class HMACSHA256(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA256", ()), _coconut.union_variant):  #73 (line in Coconut source)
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

class HMACSHA512(_coconut_union_SignMethod, _coconut.collections.namedtuple("HMACSHA512", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)



if TYPE_CHECKING:  #66 (line in Coconut source)
    SignMethod = PLAINTEXT | HMACSHA1 | HMACSHA256 | HMACSHA512  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _coconut_union_SignMethod.__union_variants__ = (PLAINTEXT, HMACSHA1, HMACSHA256, HMACSHA512)  #66 (line in Coconut source)
    _coconut_union_SignMethod.__union__ = _coconut_union_SignMethod  #66 (line in Coconut source)
    SignMethod = _coconut_union_SignMethod  #66 (line in Coconut source)

@deriving(Ord, Enum, Bounded, Read)  #77 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OAuthVersion'))  #78 (line in Coconut source)
class _coconut_union_OAuthVersion(_coconut.union_base):  #78 (line in Coconut source)
    """
    data OAuthVersion = OAuth10 | OAuth10a
    -- OAuth10 has no oauth_verifier
    """  #82 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OAuth10], _coconut.typing.Type[OAuth10a]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OAuthVersion]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('OAuth10', 'OAuth10a')  #78 (line in Coconut source)
class OAuth10(_coconut_union_OAuthVersion, _coconut.collections.namedtuple("OAuth10", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class OAuth10a(_coconut_union_OAuthVersion, _coconut.collections.namedtuple("OAuth10a", ()), _coconut.union_variant):  #84 (line in Coconut source)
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



if TYPE_CHECKING:  #78 (line in Coconut source)
    OAuthVersion = OAuth10 | OAuth10a  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_OAuthVersion.__union_variants__ = (OAuth10, OAuth10a)  #78 (line in Coconut source)
    _coconut_union_OAuthVersion.__union__ = _coconut_union_OAuthVersion  #78 (line in Coconut source)
    OAuthVersion = _coconut_union_OAuthVersion  #78 (line in Coconut source)

class OAuth(_coconut.typing.NamedTuple("OAuth", [("oauthServerName", 'str'), ("oauthRequestUri", 'str'), ("oauthAccessTokenUri", 'str'), ("oauthAuthorizeUri", 'str'), ("oauthSignatureMethod", 'SignMethod'), ("oauthConsumerKey", 'bytes'), ("oauthConsumerSecret", 'bytes'), ("oauthCallback", 'Maybe[bytes]'), ("oauthRealm", 'Maybe[bytes]'), ("oauthVersion", 'OAuthVersion')])):  #87 (line in Coconut source)
    """
    data OAuth = OAuth {oauthServerName :: String, oauthRequestUri :: String, ...}
    -- an application; make one from newOAuth
    """  #102 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('oauthServerName', 'oauthRequestUri', 'oauthAccessTokenUri', 'oauthAuthorizeUri', 'oauthSignatureMethod', 'oauthConsumerKey', 'oauthConsumerSecret', 'oauthCallback', 'oauthRealm', 'oauthVersion')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        oauthServerName: str  #87 (line in Coconut source)
        oauthRequestUri: str  #87 (line in Coconut source)
        oauthAccessTokenUri: str  #87 (line in Coconut source)
        oauthAuthorizeUri: str  #87 (line in Coconut source)
        oauthSignatureMethod: SignMethod  #87 (line in Coconut source)
        oauthConsumerKey: bytes  #87 (line in Coconut source)
        oauthConsumerSecret: bytes  #87 (line in Coconut source)
        oauthCallback: Maybe[bytes]  #87 (line in Coconut source)
        oauthRealm: Maybe[bytes]  #87 (line in Coconut source)
        oauthVersion: OAuthVersion  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oauthServerName, oauthRequestUri, oauthAccessTokenUri, oauthAuthorizeUri, oauthSignatureMethod, oauthConsumerKey, oauthConsumerSecret, oauthCallback, oauthRealm, oauthVersion,) = _coconut.data_field_getters(10)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    def __new__(cls,  #87 (line in Coconut source)
        oauthServerName: str="",  #88 (line in Coconut source)
        oauthRequestUri: str="",  #89 (line in Coconut source)
        oauthAccessTokenUri: str="",  #90 (line in Coconut source)
        oauthAuthorizeUri: str="",  #91 (line in Coconut source)
        oauthSignatureMethod: SignMethod=HMACSHA1(),  #92 (line in Coconut source)
        oauthConsumerKey: bytes=b"",  #93 (line in Coconut source)
        oauthConsumerSecret: bytes=b"",  #94 (line in Coconut source)
        oauthCallback: Maybe[bytes]=nothing,  #95 (line in Coconut source)
        oauthRealm: Maybe[bytes]=nothing,  #96 (line in Coconut source)
        oauthVersion: OAuthVersion=OAuth10a()):  #97 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (oauthServerName, oauthRequestUri, oauthAccessTokenUri, oauthAuthorizeUri, oauthSignatureMethod, oauthConsumerKey, oauthConsumerSecret, oauthCallback, oauthRealm, oauthVersion))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #87 (line in Coconut source)
        _field_defaults = {"oauthServerName": __new__.__defaults__[0], "oauthRequestUri": __new__.__defaults__[1], "oauthAccessTokenUri": __new__.__defaults__[2], "oauthAuthorizeUri": __new__.__defaults__[3], "oauthSignatureMethod": __new__.__defaults__[4], "oauthConsumerKey": __new__.__defaults__[5], "oauthConsumerSecret": __new__.__defaults__[6], "oauthCallback": __new__.__defaults__[7], "oauthRealm": __new__.__defaults__[8], "oauthVersion": __new__.__defaults__[9]}  #87 (line in Coconut source)
    __record_syntax__ = True  #103 (line in Coconut source)

    @staticmethod  #105 (line in Coconut source)
    def __def__() -> OAuth:  #106 (line in Coconut source)
        return newOAuth  #106 (line in Coconut source)


#: newOAuth :: OAuth
#: -- set at least oauthConsumerKey and oauthConsumerSecret, which come from
#: --  the service

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oauthServerName', 'oauthRequestUri', 'oauthAccessTokenUri', 'oauthAuthorizeUri', 'oauthSignatureMethod', 'oauthConsumerKey', 'oauthConsumerSecret', 'oauthCallback', 'oauthRealm', 'oauthVersion'))  #106 (line in Coconut source)

newOAuth: OAuth = OAuth()  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


class OAuthException(Exception):  #115 (line in Coconut source)
    """
    newtype OAuthException = OAuthException String
    """  #118 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #120 (line in Coconut source)
        return (isinstance)(other, OAuthException) and self.args == other.args  #120 (line in Coconut source)


    def __hash__(self) -> int:  #122 (line in Coconut source)
        return hash(self.args)  #122 (line in Coconut source)


# Credentials:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #122 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #122 (line in Coconut source)

class Credential(_coconut.typing.NamedTuple("Credential", [("unCredential", 'SimpleQuery')])):  #128 (line in Coconut source)
    """
    newtype Credential = Credential {unCredential :: [(ByteString, ByteString)]}
    -- a token and its secret, and other parameters
    """  #132 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('unCredential',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        unCredential: SimpleQuery  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unCredential,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    __record_syntax__ = True  #133 (line in Coconut source)


#: emptyCredential :: Credential
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unCredential',))  #133 (line in Coconut source)

emptyCredential: Credential = Credential([])  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)


def newCredential(token: bytes, secret: bytes) -> Credential:  #140 (line in Coconut source)
    """
    newCredential :: ByteString -> ByteString -> Credential
    """  #143 (line in Coconut source)
    return Credential([(b"oauth_token", token), (b"oauth_token_secret", secret)])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCredential)  #140 (line in Coconut source)


def insert(name: bytes, value: bytes, cred: Credential) -> Credential:  #147 (line in Coconut source)
    """
    insert :: ByteString -> ByteString -> Credential -> Credential
    """  #150 (line in Coconut source)
    return Credential([(name, value), *delete(name, cred).unCredential])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #147 (line in Coconut source)


def inserts(params: SimpleQuery, cred: Credential) -> Credential:  #154 (line in Coconut source)
    """
    inserts :: [(ByteString, ByteString)] -> Credential -> Credential
    """  #157 (line in Coconut source)
    return reduce(lambda so_far, param: insert(*param, so_far), params[::-1], cred)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inserts)  #154 (line in Coconut source)


def delete(name: bytes, cred: Credential) -> Credential:  #161 (line in Coconut source)
    """
    delete :: ByteString -> Credential -> Credential
    """  #164 (line in Coconut source)
    return Credential([(key, value) for key, value in cred.unCredential if key != name])  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def injectVerifier(verifier: bytes, cred: Credential) -> Credential:  #168 (line in Coconut source)
    """
    injectVerifier :: ByteString -> Credential -> Credential
    -- with what the service gave the user, for getAccessToken
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(insert)(b"oauth_verifier", verifier, cred)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(injectVerifier)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _get(name: bytes, cred: Credential) -> bytes:  #176 (line in Coconut source)
    return _coconut_tail_call_of(dict(cred.unCredential[::-1]).get)(name, b"")  #176 (line in Coconut source)


# Signing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #176 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def paramEncode(s: bytes) -> bytes:  #182 (line in Coconut source)
    """
    paramEncode :: ByteString -> ByteString
    -- percent-encodes everything but letters, digits, and -._~
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(urlEncode)(True, s)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paramEncode)  #182 (line in Coconut source)


def _is_form(headers: _coconut.typing.Sequence[Header]) -> bool:  #190 (line in Coconut source)
    return any(  #190 (line in Coconut source)
        (name == hContentType and value == b"application/x-www-form-urlencoded" for name, value in headers))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_form)  #190 (line in Coconut source)


@do  #195 (line in Coconut source)
async def _load_body(req: Request) -> IO[bytes]:  #196 (line in Coconut source)
    """The whole body, even if it's one that would be streamed."""  #197 (line in Coconut source)
    _coconut_case_match_to_0 = _simplify(req.requestBody)  #198 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #199 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #199 (line in Coconut source)
        contents = _coconut_sentinel  #199 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #199 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #199 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[0]  #199 (line in Coconut source)
            _coconut_case_match_check_0 = True  #199 (line in Coconut source)
    if _coconut_case_match_check_0:  #199 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #199 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
        return IO.__pure__(contents)  #200 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #201 (line in Coconut source)
            _coconut_match_set_name_gives_popper = _coconut_sentinel  #201 (line in Coconut source)
            gives_popper = _coconut_sentinel  #201 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #201 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #201 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #201 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #201 (line in Coconut source)
                    _coconut_match_set_name_gives_popper = _coconut_match_temp_2[1]  #201 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #201 (line in Coconut source)
        if _coconut_case_match_check_0:  #201 (line in Coconut source)
            gives_popper = _coconut_match_set_name_gives_popper  #201 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #201 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, gives_popper)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #201 (line in Coconut source)
            return asIO(gives_popper(lambda popper: (fmap)(b"".join, brConsume(popper))))  #202 (line in Coconut source)


#: what's in a credential that's never sent or signed
    if _coconut_case_match_check_0 is False:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #198 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #198 (line in Coconut source)
                _coconut.match_already_handled()  #198 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #198 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #198 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(_coconut_case_match_to_0)[0]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #198 (line in Coconut source)
                    _coconut.match_already_handled()  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #198 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #198 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_body)  #195 (line in Coconut source)


_SECRET = frozenset({b"realm", b"oauth_token_secret"})  #206 (line in Coconut source)


def _public(params: SimpleQuery) -> SimpleQuery:  #209 (line in Coconut source)
    return [(name, value) for name, value in params if name not in _SECRET]  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public)  #209 (line in Coconut source)


def _base_string(cred: Credential, req: Request, body: bytes) -> bytes:  #212 (line in Coconut source)
    """What's signed: the method, the URL, and every parameter, in order."""  #213 (line in Coconut source)
    _coconut_where_scheme_0, _coconut_where_usual_port_0 = (b"https", 443) if req.secure else (b"http", 80)  #215 (line in Coconut source)
    _coconut_where_port_0 = b"" if req.port == _coconut_where_usual_port_0 else b":%d" % req.port  #216 (line in Coconut source)
    _coconut_where_url_0 = b"%b://%b%b%b" % (_coconut_where_scheme_0, req.host.lower(), _coconut_where_port_0, req.path)  #217 (line in Coconut source)
    _coconut_where_form_0 = parseSimpleQuery(body) if _is_form(req.requestHeaders) else []  #218 (line in Coconut source)
    _coconut_where_everything_0 = [*parseSimpleQuery(req.queryString), *_coconut_where_form_0, *_public(cred.unCredential)]  #219 (line in Coconut source)
    _coconut_where_params_0 = sorted(((paramEncode(name), paramEncode(value)) for name, value in _coconut_where_everything_0))  #220 (line in Coconut source)


    return b"&".join(map(paramEncode, (req.method.upper(), _coconut_where_url_0, b"&".join((b"%b=%b" % param for param in _coconut_where_params_0)))))  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base_string)  #212 (line in Coconut source)


if TYPE_CHECKING:  #223 (line in Coconut source)
    def _algorithm(how: SignMethod) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Optional[HashAlgorithm]]):  #223 (line in Coconut source)
        """The name of a way to sign, and the hash that it uses."""  #223 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #223 (line in Coconut source)
            if _coconut.isinstance(how, PLAINTEXT) or _coconut.isinstance(how, HMACSHA1) or _coconut.isinstance(how, HMACSHA256) or _coconut.isinstance(how, HMACSHA512):  #223 (line in Coconut source)
                pass  #223 (line in Coconut source)
            else:  #223 (line in Coconut source)
                _coconut.match_must_be_total(how)  #223 (line in Coconut source)
        if _coconut.isinstance(how, PLAINTEXT):  #226 (line in Coconut source)
            return (b"PLAINTEXT", None)  #226 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA1):  #227 (line in Coconut source)
            return (b"HMAC-SHA1", SHA1())  #227 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA256):  #228 (line in Coconut source)
            return (b"HMAC-SHA256", SHA256())  #228 (line in Coconut source)
        if _coconut.isinstance(how, HMACSHA512):  #229 (line in Coconut source)
            return (b"HMAC-SHA512", SHA512())  #229 (line in Coconut source)


        raise _coconut.NotImplementedError  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    @_coconut_match_params('1 how', {"how": 'SignMethod', "return": '(_coconut.typing.Tuple[bytes, _coconut.typing.Optional[HashAlgorithm]])'})  #223 (line in Coconut source)
    def _algorithm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """The name of a way to sign, and the hash that it uses."""  #223 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        if not _coconut_match_check_0:  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PLAINTEXT):  #226 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, PLAINTEXT, 'PLAINTEXT', 0)  #226 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_0 = True  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)

                return (b"PLAINTEXT", None)  #226 (line in Coconut source)

        if not _coconut_match_check_0:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, HMACSHA1):  #227 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, HMACSHA1, 'HMACSHA1', 0)  #227 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_0 = True  #227 (line in Coconut source)
            if _coconut_match_check_0:  #227 (line in Coconut source)

                return (b"HMAC-SHA1", SHA1())  #227 (line in Coconut source)

        if not _coconut_match_check_0:  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, HMACSHA256):  #228 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, HMACSHA256, 'HMACSHA256', 0)  #228 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_0 = True  #228 (line in Coconut source)
            if _coconut_match_check_0:  #228 (line in Coconut source)

                return (b"HMAC-SHA256", SHA256())  #228 (line in Coconut source)

        if not _coconut_match_check_0:  #229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, HMACSHA512):  #229 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, HMACSHA512, 'HMACSHA512', 0)  #229 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_0 = True  #229 (line in Coconut source)
            if _coconut_match_check_0:  #229 (line in Coconut source)

                return (b"HMAC-SHA512", SHA512())  #229 (line in Coconut source)



        if _coconut_match_check_0 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _algorithm:', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def genSign(app: OAuth, cred: Credential, req: Request) -> IO[bytes]:  #232 (line in Coconut source)
    """
    genSign :: MonadIO m => OAuth -> Credential -> Request -> m ByteString
    -- the signature of a request
    """  #236 (line in Coconut source)
    _coconut_where_key_0 = b"&".join(map(paramEncode, (app.oauthConsumerSecret, _get(b"oauth_token_secret", cred))))  #240 (line in Coconut source)
    _coconut_where__name_0, _coconut_where_hashed_0 = _algorithm(app.oauthSignatureMethod)  #241 (line in Coconut source)


    if _coconut_where_hashed_0 is None:  #237 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(_coconut_where_key_0)  #237 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #237 (line in Coconut source)
        lambda body: convertToBase(Base64(), hmac(_coconut_where_hashed_0, _coconut_where_key_0, _base_string(cred, req, body))),  #238 (line in Coconut source)
        _load_body(req))  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genSign)  #232 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _with_app(app: OAuth, cred: Credential) -> Credential:  #244 (line in Coconut source)
    return _coconut_tail_call_of(inserts)([  #244 (line in Coconut source)
        (b"oauth_signature_method", _algorithm(app.oauthSignatureMethod)[0]),  #245 (line in Coconut source)
        (b"oauth_consumer_key", app.oauthConsumerKey),  #246 (line in Coconut source)
        (b"oauth_version", b"1.0")],  #247 (line in Coconut source)
        cred)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_app)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _body_hash(req: Request) -> IO[bytes]:  #251 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda body: convertToBase(Base64(), hashWith(SHA1(), body)), _load_body(req))  #252 (line in Coconut source)


#: how to put a signed credential in a request, given what goes before it in
#:  the header
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_hash)  #251 (line in Coconut source)


if TYPE_CHECKING:  #257 (line in Coconut source)
    _AddAuth = _coconut.TypeAliasType("_AddAuth", '_coconut.typing.Callable[[bytes, Credential, Request], Request]')  # type: _coconut.typing.TypeAlias  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    _AddAuth = _coconut_type_alias('_AddAuth', '_coconut.typing.Callable[[bytes, Credential, Request], Request]', _coconut.globals())  #257 (line in Coconut source)



@_coconut_tco  #260 (line in Coconut source)
def _add_auth_header(prefix: bytes, cred: Credential, req: Request) -> Request:  #260 (line in Coconut source)
    return _coconut_tail_call_of(_replace_header)(  #260 (line in Coconut source)
        hAuthorization,  #261 (line in Coconut source)
        prefix + b",".join((b'%b="%b"' % (paramEncode(k), paramEncode(v)) for k, v in _public(cred.unCredential))),  #262 (line in Coconut source)
        req)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_auth_header)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def addAuthBody(_: T.Any, cred: Credential, req: Request) -> Request:  #267 (line in Coconut source)
    """
    addAuthBody :: a -> Credential -> Request -> Request
    -- puts the credential in a form, rather than in a header, for
    --  accessTokenAddAuth
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodedBody)(_public(cred.unCredential), req)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAuthBody)  #267 (line in Coconut source)


@do  #276 (line in Coconut source)
async def _sign(app: OAuth, cred: Credential, with_hash: bool, add_auth: _AddAuth, req: Request) -> IO[Request]:  #277 (line in Coconut source)
    nonce = await getRandomBytes(16)  #278 (line in Coconut source)
    seconds = await getPOSIXTime  #279 (line in Coconut source)
# (https://oauth.googlecode.com/svn/spec/ext/body_hash/1.0/oauth-bodyhash.html, for bodies that aren't forms)
    hashes: SimpleQuery = (  #281 (line in Coconut source)
        [(b"oauth_body_hash", await _body_hash(req)),] if with_hash and not _is_form(req.requestHeaders) else [])  #282 (line in Coconut source)
    token = inserts([  #284 (line in Coconut source)
        *hashes,  #285 (line in Coconut source)
        (b"oauth_nonce", nonce.hex().encode()),  #286 (line in Coconut source)
        (b"oauth_timestamp", b"%d" % int(nominalDiffTimeToSeconds(seconds)))],  #287 (line in Coconut source)
        _with_app(app, cred))  #288 (line in Coconut source)
    signature = await genSign(app, token, req)  #289 (line in Coconut source)
    prefix = maybe(b"OAuth ", lambda realm: b'OAuth realm="%b",' % realm, app.oauthRealm)  #290 (line in Coconut source)
    return IO.__pure__(add_auth(prefix, insert(b"oauth_signature", signature, token), req))  #291 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #276 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def signOAuth(app: OAuth, cred: Credential, req: Request) -> IO[Request]:  #294 (line in Coconut source)
    """
    signOAuth :: MonadIO m => OAuth -> Credential -> Request -> m Request
    -- the request, with a header that shows it comes from the application,
    --  on behalf of the user whose credential it is
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_sign)(app, cred, True, _add_auth_header, req)  #300 (line in Coconut source)


# Checking signatures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signOAuth)  #294 (line in Coconut source)


def _parse_auth(header: bytes) -> SimpleQuery:  #306 (line in Coconut source)
    """The parameters of a header, decoded."""  #307 (line in Coconut source)
    return [  #308 (line in Coconut source)
        (name.strip(), parseSimpleQuery(b"x=" + value.strip().strip(b'"').replace(b"+", b"%2B"))[0][1])  #309 (line in Coconut source)
        for name, _eq, value in (part.partition(b"=") for part in header[len(b"OAuth "):].split(b",") if part.strip())]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_auth)  #306 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def _checked(ok: bool, what: str) -> ExceptT[OAuthException, IO, Unit]:  #314 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(IO.__pure__(Right(()) if ok else Left(OAuthException(what))))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #314 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def checkOAuth(app: OAuth, cred: Credential, req: Request) -> ExceptT[OAuthException, IO, Request]:  #318 (line in Coconut source)
    """
    checkOAuth :: MonadIO m => OAuth -> Credential -> Request -> ExceptT OAuthException m Request
    -- whether a request was signed with the application's secret and the
    --  credential's, in its header or its form. (It's still up to the server
    --  to check that the oauth_timestamp is recent, and the oauth_nonce new.)
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(_check(app, cred, req))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkOAuth)  #318 (line in Coconut source)


@do  #328 (line in Coconut source)
async def _check(app: OAuth, cred: Credential, req: Request) -> IO[Either[OAuthException, Request]]:  #329 (line in Coconut source)
    body = await _load_body(req)  #330 (line in Coconut source)
    headers = [value for name, value in req.requestHeaders if name == hAuthorization and value.startswith(b"OAuth ")]  #331 (line in Coconut source)
    form = parseSimpleQuery(body) if _is_form(req.requestHeaders) else []  #332 (line in Coconut source)
    sent = dict(_parse_auth(headers[0]) if headers else form)  #333 (line in Coconut source)
# (what's in a form is signed as part of that)
    ours = {name for name, _value in cred.unCredential}  #335 (line in Coconut source)
    params = [(k, v) for k, v in sent.items() if k not in {b"realm", b"oauth_signature", *ours}] if headers else []  #336 (line in Coconut source)
    unsigned = renderSimpleQuery(False, [(k, v) for k, v in form if k != b"oauth_signature"])  #337 (line in Coconut source)
# (a credential's token can be in both a form and the credential, but it was only signed once)
    known = _with_app(app, inserts(params, cred)) if headers else Credential([  #339 (line in Coconut source)
        (b"oauth_token_secret", _get(b"oauth_token_secret", cred)),])  #340 (line in Coconut source)
    signature = await genSign(app, known, req if headers else req._replace(requestBody=RequestBodyBS(unsigned)))  #342 (line in Coconut source)
    actual_hash = await _body_hash(req)  #343 (line in Coconut source)
    result: Either[OAuthException, Request] = (  #344 (line in Coconut source)
        Left(OAuthException("oauth_signature parameter not found")) if b"oauth_signature" not in sent  #345 (line in Coconut source)
        else Left(OAuthException("Failed test of oauth_body_hash"))  #346 (line in Coconut source)
        if not constEq(sent.get(b"oauth_body_hash", actual_hash), actual_hash)  #347 (line in Coconut source)
        else Left(OAuthException("Failed test of oauth_signature"))  #348 (line in Coconut source)
        if not constEq(sent[b"oauth_signature"], signature)  #349 (line in Coconut source)
        else Right(req))  #350 (line in Coconut source)
    return IO.__pure__(result)  #352 (line in Coconut source)


# Getting credentials:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #328 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def addScope(scope: bytes, req: Request) -> Request:  #358 (line in Coconut source)
    """
    addScope :: ByteString -> Request -> Request
    """  #361 (line in Coconut source)
    if scope:  #362 (line in Coconut source)
        return _coconut_tail_call_of(urlEncodedBody)([(b"scope", scope),], req)  #362 (line in Coconut source)
    return req  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addScope)  #358 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def addMaybeProxy(proxy: Maybe[Proxy], req: Request) -> Request:  #365 (line in Coconut source)
    """
    addMaybeProxy :: Maybe Proxy -> Request -> Request
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=proxy)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMaybeProxy)  #365 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def _credential_from(res: Response[bytes]) -> Either[Response[bytes], Credential]:  #372 (line in Coconut source)
    if res.responseStatus == status200:  #373 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Credential(parseSimpleQuery(res.responseBody)))  #373 (line in Coconut source)
    return _coconut_tail_call_of(Left)(res)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_credential_from)  #372 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def _or_throw(what: str, result: Either[Response[bytes], Credential]) -> IO[Credential]:  #376 (line in Coconut source)
    _coconut_case_match_to_1 = result  #377 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #378 (line in Coconut source)
    if TYPE_CHECKING:  #378 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #378 (line in Coconut source)
        _coconut_match_set_name_cred = _coconut_sentinel  #378 (line in Coconut source)
        cred = _coconut_sentinel  #378 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #378 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #378 (line in Coconut source)
            _coconut_match_set_name_cred = _coconut_match_temp_11[0]  #378 (line in Coconut source)
            _coconut_case_match_check_1 = True  #378 (line in Coconut source)
    if _coconut_case_match_check_1:  #378 (line in Coconut source)
        cred = _coconut_match_set_name_cred  #378 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #378 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(cred)  #378 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #379 (line in Coconut source)
        if TYPE_CHECKING:  #379 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #379 (line in Coconut source)
            _coconut_match_set_name_res = _coconut_sentinel  #379 (line in Coconut source)
            res = _coconut_sentinel  #379 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #379 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #379 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #379 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_12[0]  #379 (line in Coconut source)
                _coconut_case_match_check_1 = True  #379 (line in Coconut source)
        if _coconut_case_match_check_1:  #379 (line in Coconut source)
            res = _coconut_match_set_name_res  #379 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #379 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(OAuthException(f"{what} Failed: {res.responseBody.decode('utf-8', 'replace')}"))  #379 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #377 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #377 (line in Coconut source)
                _coconut.match_already_handled()  #377 (line in Coconut source)
            else:  #377 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #377 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #377 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_1)  #377 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_throw)  #376 (line in Coconut source)


@do  #382 (line in Coconut source)
async def _post(url: str, hook: _coconut.typing.Callable[[Request], Request], sign: _coconut.typing.Callable[[Request], IO[Request]], manager: Manager) -> IO[T.Any]:  #383 (line in Coconut source)
    req = await asIO(parseUrl(url))  #384 (line in Coconut source)
    signed = await sign(hook(setRequestIgnoreStatus(req)._replace(method=b"POST")))  #385 (line in Coconut source)
    return (fmap)(_credential_from, httpLbs(signed, manager))  #386 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_post)  #382 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def getTemporaryCredential_(hook: _coconut.typing.Callable[[Request], Request], app: OAuth, manager: Manager) -> IO[Credential]:  #389 (line in Coconut source)
    """
    getTemporaryCredential' :: MonadIO m => (Request -> Request) -> OAuth -> Manager -> m Credential
    -- given what else to do to the request
    """  #393 (line in Coconut source)
    _coconut_where_cred_0 = maybe(  #395 (line in Coconut source)
        emptyCredential, lambda callback: insert(b"oauth_callback", callback, emptyCredential), app.oauthCallback)  #396 (line in Coconut source)

    @_coconut_tco  #399 (line in Coconut source)
    def _coconut_where_sign_0(req: Request) -> IO[Request]:  #399 (line in Coconut source)
        return _coconut_tail_call_of(_sign)(app, _coconut_where_cred_0, False, _add_auth_header, req)  #399 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_sign_0, None, lambda: {"Request": lambda: Request, "IO": lambda: IO})  #399 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_post(app.oauthRequestUri, hook, _coconut_where_sign_0, manager), _coconut_partial(_or_throw, "Gaining OAuth Temporary Credential"))  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredential_)  #389 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def getTemporaryCredential(app: OAuth, manager: Manager) -> IO[Credential]:  #402 (line in Coconut source)
    """
    getTemporaryCredential :: MonadIO m => OAuth -> Manager -> m Credential
    -- what authorizeUrl needs
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(ident, app, manager)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredential)  #402 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def getTemporaryCredentialWithScope(scope: bytes, app: OAuth, manager: Manager) -> IO[Credential]:  #410 (line in Coconut source)
    """
    getTemporaryCredentialWithScope :: MonadIO m => ByteString -> OAuth -> Manager -> m Credential
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(_coconut_partial(addScope, scope), app, manager)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredentialWithScope)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def getTemporaryCredentialProxy(proxy: Maybe[Proxy], app: OAuth, manager: Manager) -> IO[Credential]:  #417 (line in Coconut source)
    """
    getTemporaryCredentialProxy :: MonadIO m => Maybe Proxy -> OAuth -> Manager -> m Credential
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(getTemporaryCredential_)(_coconut_partial(addMaybeProxy, proxy), app, manager)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTemporaryCredentialProxy)  #417 (line in Coconut source)


def authorizeUrl_(params: _coconut.typing.Callable[[OAuth, Credential], SimpleQuery], app: OAuth, cred: Credential) -> str:  #424 (line in Coconut source)
    """
    authorizeUrl' :: (OAuth -> Credential -> SimpleQuery) -> OAuth -> Credential -> String
    -- with other parameters than the application's key
    """  #428 (line in Coconut source)
    _coconut_where_callback_0 = maybe([], lambda uri: [(b"oauth_callback", uri),], app.oauthCallback)  #430 (line in Coconut source)
    _coconut_where_token_0 = (b"oauth_token", _get(b"oauth_token", cred))  #431 (line in Coconut source)


    return app.oauthAuthorizeUri + renderSimpleQuery(True, [*_coconut_where_callback_0, _coconut_where_token_0, *params(app, cred)]).decode()  #429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(authorizeUrl_)  #424 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def authorizeUrl(app: OAuth, cred: Credential) -> str:  #434 (line in Coconut source)
    """
    authorizeUrl :: OAuth -> Credential -> String
    -- where the user goes to let the application in, given a temporary
    --  credential. The service then gives them a verifier.
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(authorizeUrl_)(lambda app_, _cred: [(b"oauth_consumer_key", app_.oauthConsumerKey),], app, cred)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(authorizeUrl)  #434 (line in Coconut source)


class AccessTokenRequest(_coconut.typing.NamedTuple("AccessTokenRequest", [("accessTokenAddAuth", '_AddAuth'), ("accessTokenRequestHook", '_coconut.typing.Callable[[Request], Request]'), ("accessTokenOAuth", 'OAuth'), ("accessTokenTemporaryCredential", 'Credential'), ("accessTokenManager", 'Manager')])):  #443 (line in Coconut source)
    """
    data AccessTokenRequest = AccessTokenRequest {accessTokenAddAuth :: ByteString -> Credential -> Request -> Request, ...}
    """  #452 (line in Coconut source)


    __slots__ = ()  #443 (line in Coconut source)
    _coconut_is_data = True  #443 (line in Coconut source)
    __match_args__ = ('accessTokenAddAuth', 'accessTokenRequestHook', 'accessTokenOAuth', 'accessTokenTemporaryCredential', 'accessTokenManager')  #443 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #443 (line in Coconut source)
    def __eq__(self, other):  #443 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #443 (line in Coconut source)
    def __hash__(self):  #443 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #443 (line in Coconut source)
    if not TYPE_CHECKING:  #443 (line in Coconut source)
        accessTokenAddAuth: _AddAuth  #443 (line in Coconut source)
        accessTokenRequestHook: _coconut.typing.Callable[[Request], Request]  #443 (line in Coconut source)
        accessTokenOAuth: OAuth  #443 (line in Coconut source)
        accessTokenTemporaryCredential: Credential  #443 (line in Coconut source)
        accessTokenManager: Manager  #443 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #443 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #443 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #443 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #443 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #443 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accessTokenAddAuth, accessTokenRequestHook, accessTokenOAuth, accessTokenTemporaryCredential, accessTokenManager,) = _coconut.data_field_getters(5)  #443 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #443 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accessTokenAddAuth', 'accessTokenRequestHook', 'accessTokenOAuth', 'accessTokenTemporaryCredential', 'accessTokenManager'))  #443 (line in Coconut source)

def defaultAccessTokenRequest(app: OAuth, cred: Credential, manager: Manager) -> AccessTokenRequest:  #455 (line in Coconut source)
    """
    defaultAccessTokenRequest :: OAuth -> Credential -> Manager -> AccessTokenRequest
    """  #458 (line in Coconut source)
    return AccessTokenRequest(_add_auth_header, ident, app, cred, manager)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultAccessTokenRequest)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def getAccessTokenWith(params: AccessTokenRequest) -> IO[Either[Response[bytes], Credential]]:  #462 (line in Coconut source)
    """
    getAccessTokenWith :: MonadIO m => AccessTokenRequest -> m (Either (Response ByteString) Credential)
    -- or the response, if it wasn't a success
    """  #466 (line in Coconut source)
    _coconut_where_app_0 = params.accessTokenOAuth  #468 (line in Coconut source)
    _coconut_where_given_0 = params.accessTokenTemporaryCredential  #469 (line in Coconut source)
    _coconut_where_cred_1 = delete(b"oauth_verifier", _coconut_where_given_0) if _coconut_where_app_0.oauthVersion == OAuth10() else _coconut_where_given_0  #470 (line in Coconut source)

    @_coconut_tco  #472 (line in Coconut source)
    def _coconut_where_sign_1(req: Request) -> IO[Request]:  #472 (line in Coconut source)
        return _coconut_tail_call_of(_sign)(_coconut_where_app_0, _coconut_where_cred_1, False, params.accessTokenAddAuth, req)  #472 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_sign_1, None, lambda: {"Request": lambda: Request, "IO": lambda: IO})  #472 (line in Coconut source)


    return _coconut_tail_call_of(_post)(_coconut_where_app_0.oauthAccessTokenUri, params.accessTokenRequestHook, _coconut_where_sign_1, params.accessTokenManager)  #467 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTokenWith)  #462 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def getAccessToken_(hook: _coconut.typing.Callable[[Request], Request], app: OAuth, cred: Credential, manager: Manager) -> IO[Credential]:  #475 (line in Coconut source)
    """
    getAccessToken' :: MonadIO m => (Request -> Request) -> OAuth -> Credential -> Manager -> m Credential
    """  #478 (line in Coconut source)
    _coconut_where_params_1 = defaultAccessTokenRequest(app, cred, manager)._replace(accessTokenRequestHook=hook)  #480 (line in Coconut source)


    return _coconut_tail_call_of((bind))(getAccessTokenWith(_coconut_where_params_1), _coconut_partial(_or_throw, "Gaining OAuth Token Credential"))  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessToken_)  #475 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def getAccessToken(app: OAuth, cred: Credential, manager: Manager) -> IO[Credential]:  #483 (line in Coconut source)
    """
    getAccessToken :: MonadIO m => OAuth -> Credential -> Manager -> m Credential
    -- the credential to sign requests with, given the temporary one with the
    --  user's verifier
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(getAccessToken_)(ident, app, cred, manager)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessToken)  #483 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def getAccessTokenProxy(proxy: Maybe[Proxy], app: OAuth, cred: Credential, manager: Manager) -> IO[Credential]:  #492 (line in Coconut source)
    """
    getAccessTokenProxy :: MonadIO m => Maybe Proxy -> OAuth -> Credential -> Manager -> m Credential
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(getAccessToken_)(_coconut_partial(addMaybeProxy, proxy), app, cred, manager)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTokenProxy)  #492 (line in Coconut source)


getTokenCredential = getAccessToken  #499 (line in Coconut source)
getTokenCredentialProxy = getAccessTokenProxy  #500 (line in Coconut source)


__all__ = [  #503 (line in Coconut source)
    "signOAuth",  #504 (line in Coconut source)
    "SignMethod",  #505 (line in Coconut source)
    "OAuthVersion",  #506 (line in Coconut source)
    "OAuth",  #507 (line in Coconut source)
    "newOAuth",  #508 (line in Coconut source)
    "OAuthException",  #509 (line in Coconut source)
    "Credential",  #510 (line in Coconut source)
    "emptyCredential",  #511 (line in Coconut source)
    "newCredential",  #512 (line in Coconut source)
    "insert",  #513 (line in Coconut source)
    "inserts",  #514 (line in Coconut source)
    "delete",  #515 (line in Coconut source)
    "injectVerifier",  #516 (line in Coconut source)
    "paramEncode",  #517 (line in Coconut source)
    "genSign",  #518 (line in Coconut source)
    "addAuthBody",  #519 (line in Coconut source)
    "checkOAuth",  #520 (line in Coconut source)
    "addScope",  #521 (line in Coconut source)
    "addMaybeProxy",  #522 (line in Coconut source)
    "getTemporaryCredential_",  #523 (line in Coconut source)
    "getTemporaryCredential",  #524 (line in Coconut source)
    "getTemporaryCredentialWithScope",  #525 (line in Coconut source)
    "getTemporaryCredentialProxy",  #526 (line in Coconut source)
    "authorizeUrl_",  #527 (line in Coconut source)
    "authorizeUrl",  #528 (line in Coconut source)
    "AccessTokenRequest",  #529 (line in Coconut source)
    "defaultAccessTokenRequest",  #530 (line in Coconut source)
    "getAccessTokenWith",  #531 (line in Coconut source)
    "getAccessToken_",  #532 (line in Coconut source)
    "getAccessToken",  #533 (line in Coconut source)
    "getAccessTokenProxy",  #534 (line in Coconut source)
    "getTokenCredential",  #535 (line in Coconut source)
    "getTokenCredentialProxy"]  #536 (line in Coconut source)
