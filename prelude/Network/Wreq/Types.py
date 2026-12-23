#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1aa6fb54

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Network/Wreq/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq.Types: the types that Network.Wreq's functions take and give, and
what can be sent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #13 (line in Coconut source)
from prelude.Data.Aeson import Value  #14 (line in Coconut source)
from prelude.Data.Aeson import encode  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #16 (line in Coconut source)
from prelude.Network.HTTP.Client import BodyReader  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import CookieJar  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import HistoriedResponse  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import ManagerSettings  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBody  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import getUri  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import urlEncodedBody  #17 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import createCookieJar  #31 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import Part  #32 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import formDataBody  #32 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import tlsManagerSettings  #33 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hUserAgent  #34 (line in Coconut source)


#: type ContentType = ByteString
if TYPE_CHECKING:  #38 (line in Coconut source)
    ContentType = _coconut.TypeAliasType("ContentType", 'bytes')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    ContentType = _coconut_type_alias('ContentType', 'bytes', _coconut.globals())  #38 (line in Coconut source)

#: type Mgr = Either ManagerSettings Manager
#: -- a manager, or what to make one from for each request
if TYPE_CHECKING:  #41 (line in Coconut source)
    Mgr = _coconut.TypeAliasType("Mgr", 'Either[ManagerSettings, Manager]')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    Mgr = _coconut_type_alias('Mgr', 'Either[ManagerSettings, Manager]', _coconut.globals())  #41 (line in Coconut source)

#: type ResponseChecker = Request -> Response BodyReader -> IO ()
if TYPE_CHECKING:  #43 (line in Coconut source)
    ResponseChecker = _coconut.TypeAliasType("ResponseChecker", '_coconut.typing.Callable[[Request, Response[BodyReader]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    ResponseChecker = _coconut_type_alias('ResponseChecker', '_coconut.typing.Callable[[Request, Response[BodyReader]], IO[Unit]]', _coconut.globals())  #43 (line in Coconut source)



# Authentication:


class _coconut_union_AWSAuthVersion(_coconut.union_base):  #49 (line in Coconut source)
    """
    data AWSAuthVersion = AWSv4
    """  #52 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[AWSv4], ...]]'  #49 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AWSAuthVersion]]'  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_union_variants = ('AWSv4',)  #49 (line in Coconut source)
_coconut.class_named(_coconut_py_str('AWSAuthVersion'))(_coconut_union_AWSAuthVersion)  #49 (line in Coconut source)
class AWSv4(_coconut_union_AWSAuthVersion, _coconut.collections.namedtuple("AWSv4", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)



if TYPE_CHECKING:  #49 (line in Coconut source)
    AWSAuthVersion = AWSv4  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _coconut_union_AWSAuthVersion.__union_variants__ = (AWSv4,)  #49 (line in Coconut source)
    _coconut_union_AWSAuthVersion.__union__ = _coconut_union_AWSAuthVersion  #49 (line in Coconut source)
    AWSAuthVersion = _coconut_union_AWSAuthVersion  #49 (line in Coconut source)

class _coconut_union_Auth(_coconut.union_base):  #56 (line in Coconut source)
    """
    data Auth
        = BasicAuth ByteString ByteString
        | OAuth2Bearer ByteString
        | OAuth2Token ByteString
        | AWSAuth AWSAuthVersion ByteString ByteString (Maybe ByteString)
        | AWSFullAuth AWSAuthVersion ByteString ByteString (Maybe ByteString) (Maybe (ByteString, ByteString))
        | OAuth1 ByteString ByteString ByteString ByteString
    -- Network.Wreq has functions that make these
    """  #66 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BasicAuth], _coconut.typing.Type[OAuth2Bearer], _coconut.typing.Type[OAuth2Token], _coconut.typing.Type[AWSAuth], _coconut.typing.Type[AWSFullAuth], _coconut.typing.Type[OAuth1]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Auth]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('BasicAuth', 'OAuth2Bearer', 'OAuth2Token', 'AWSAuth', 'AWSFullAuth', 'OAuth1')  #56 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Auth'))(_coconut_union_Auth)  #56 (line in Coconut source)
class BasicAuth(_coconut_union_Auth, _coconut.typing.NamedTuple("BasicAuth", [("user", 'bytes'), ("password", 'bytes')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('user', 'password')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        user: bytes  #67 (line in Coconut source)
        password: bytes  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user, password,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user', 'password'))  #67 (line in Coconut source)
class OAuth2Bearer(_coconut_union_Auth, _coconut.typing.NamedTuple("OAuth2Bearer", [("token", 'bytes')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('token',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        token: bytes  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (token,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('token',))  #68 (line in Coconut source)
class OAuth2Token(_coconut_union_Auth, _coconut.typing.NamedTuple("OAuth2Token", [("token", 'bytes')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('token',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        token: bytes  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (token,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('token',))  #69 (line in Coconut source)
class AWSAuth(_coconut_union_Auth, _coconut.typing.NamedTuple("AWSAuth", [("version", 'AWSAuthVersion'), ("key", 'bytes'), ("secret", 'bytes'), ("sessionToken", 'Maybe[bytes]')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('version', 'key', 'secret', 'sessionToken')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        version: AWSAuthVersion  #70 (line in Coconut source)
        key: bytes  #70 (line in Coconut source)
        secret: bytes  #70 (line in Coconut source)
        sessionToken: Maybe[bytes]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, key, secret, sessionToken,) = _coconut.data_field_getters(4)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'key', 'secret', 'sessionToken'))  #70 (line in Coconut source)
class AWSFullAuth(_coconut_union_Auth, _coconut.typing.NamedTuple("AWSFullAuth", [("version", 'AWSAuthVersion'), ("key", 'bytes'), ("secret", 'bytes'), ("sessionToken", 'Maybe[bytes]'), ("serviceAndRegion", 'Maybe[(_coconut.typing.Tuple[bytes, bytes])]')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('version', 'key', 'secret', 'sessionToken', 'serviceAndRegion')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        version: AWSAuthVersion  #71 (line in Coconut source)
        key: bytes  #71 (line in Coconut source)
        secret: bytes  #71 (line in Coconut source)
        sessionToken: Maybe[bytes]  #71 (line in Coconut source)
        serviceAndRegion: Maybe[(_coconut.typing.Tuple[bytes, bytes])]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, key, secret, sessionToken, serviceAndRegion,) = _coconut.data_field_getters(5)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'key', 'secret', 'sessionToken', 'serviceAndRegion'))  #71 (line in Coconut source)
class OAuth1(_coconut_union_Auth, _coconut.typing.NamedTuple("OAuth1", [("consumerToken", 'bytes'), ("consumerSecret", 'bytes'), ("token", 'bytes'), ("secret", 'bytes')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('consumerToken', 'consumerSecret', 'token', 'secret')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        consumerToken: bytes  #78 (line in Coconut source)
        consumerSecret: bytes  #78 (line in Coconut source)
        token: bytes  #78 (line in Coconut source)
        secret: bytes  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (consumerToken, consumerSecret, token, secret,) = _coconut.data_field_getters(4)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('consumerToken', 'consumerSecret', 'token', 'secret'))  #78 (line in Coconut source)


# Options:


if TYPE_CHECKING:  #56 (line in Coconut source)
    Auth = BasicAuth | OAuth2Bearer | OAuth2Token | AWSAuth | AWSFullAuth | OAuth1  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_Auth.__union_variants__ = (BasicAuth, OAuth2Bearer, OAuth2Token, AWSAuth, AWSFullAuth, OAuth1)  #56 (line in Coconut source)
    _coconut_union_Auth.__union__ = _coconut_union_Auth  #56 (line in Coconut source)
    Auth = _coconut_union_Auth  #56 (line in Coconut source)

class Options(_coconut.typing.NamedTuple("Options", [("manager", 'Mgr'), ("proxy", 'Maybe[Proxy]'), ("auth", 'Maybe[Auth]'), ("headers", '_coconut.typing.Sequence[Header]'), ("params", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("redirects", 'int'), ("cookies", 'Maybe[CookieJar]'), ("checkResponse", 'Maybe[ResponseChecker]')])):  #84 (line in Coconut source)
    """
    data Options = Options {
        manager :: Mgr, proxy :: Maybe Proxy, auth :: Maybe Auth, headers :: [Header], params :: [(Text, Text)],
        redirects :: Int, cookies :: Maybe CookieJar, checkResponse :: Maybe ResponseChecker
    }
    -- change defaults with the lenses of the same names, or with _replace
    """  #100 (line in Coconut source)

    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('manager', 'proxy', 'auth', 'headers', 'params', 'redirects', 'cookies', 'checkResponse')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        manager: Mgr  #84 (line in Coconut source)
        proxy: Maybe[Proxy]  #84 (line in Coconut source)
        auth: Maybe[Auth]  #84 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]  #84 (line in Coconut source)
        params: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #84 (line in Coconut source)
        redirects: int  #84 (line in Coconut source)
        cookies: Maybe[CookieJar]  #84 (line in Coconut source)
        checkResponse: Maybe[ResponseChecker]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (manager, proxy, auth, headers, params, redirects, cookies, checkResponse,) = _coconut.data_field_getters(8)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    def __new__(cls,  #84 (line in Coconut source)
        manager: Mgr=Left(tlsManagerSettings),  #85 (line in Coconut source)
        proxy: Maybe[Proxy]=nothing,  #86 (line in Coconut source)
        auth: Maybe[Auth]=nothing,  #87 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]=[(hUserAgent, b"haskell wreq"),],  #88 (line in Coconut source)
        params: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=[],  #89 (line in Coconut source)
        redirects: int=10,  #90 (line in Coconut source)
        cookies: Maybe[CookieJar]=Just(createCookieJar([])),  #91 (line in Coconut source)
        checkResponse: Maybe[ResponseChecker]=nothing):  #92 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (manager, proxy, auth, headers, params, redirects, cookies, checkResponse))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #84 (line in Coconut source)
        _field_defaults = {"manager": __new__.__defaults__[0], "proxy": __new__.__defaults__[1], "auth": __new__.__defaults__[2], "headers": __new__.__defaults__[3], "params": __new__.__defaults__[4], "redirects": __new__.__defaults__[5], "cookies": __new__.__defaults__[6], "checkResponse": __new__.__defaults__[7]}  #84 (line in Coconut source)

    def __show__(self) -> str:  #102 (line in Coconut source)
        _coconut_where_shown_0 = (  #103 (line in Coconut source)
            ("proxy", self.proxy),  #104 (line in Coconut source)
            ("auth", self.auth),  #105 (line in Coconut source)
            ("headers", self.headers),  #106 (line in Coconut source)
            ("params", self.params),  #107 (line in Coconut source)
            ("redirects", self.redirects),  #108 (line in Coconut source)
            ("cookies", self.cookies))  #109 (line in Coconut source)

        return "Options { " + ", ".join((f"{name} = {show(value)}" for name, value in _coconut_where_shown_0)) + " }"  #102 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    def __def__() -> Options:  #113 (line in Coconut source)
        return Options()  #113 (line in Coconut source)


# What can be sent:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('manager', 'proxy', 'auth', 'headers', 'params', 'redirects', 'cookies', 'checkResponse'))  #113 (line in Coconut source)

class Raw(_coconut.typing.NamedTuple("Raw", [("contentType", 'ContentType'), ("body", 'RequestBody')])):  #119 (line in Coconut source)
    """
    data Payload where Raw :: ContentType -> RequestBody -> Payload
    -- anything else
    """  #123 (line in Coconut source)


    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('contentType', 'body')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        contentType: ContentType  #119 (line in Coconut source)
        body: RequestBody  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType, body,) = _coconut.data_field_getters(2)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType', 'body'))  #119 (line in Coconut source)

Payload = Raw  #126 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def renderFormValue(x: T.Any) -> bytes:  #129 (line in Coconut source)
        """
    class FormValue a where renderFormValue :: a -> ByteString
    -- the value of a form's field: text, bytes, a number, or a Maybe of one,
    --  or () or None for an empty one. Another type can define __renderFormValue__.
    """  #129 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bytes'})  #134 (line in Coconut source)
    def renderFormValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """
    class FormValue a where renderFormValue :: a -> ByteString
    -- the value of a form's field: text, bytes, a number, or a Maybe of one,
    --  or () or None for an empty one. Another type can define __renderFormValue__.
    """  #129 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #129 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #129 (line in Coconut source)
        while True:  #129 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #129 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
            if not _coconut_match_check_0:  #136 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
                if TYPE_CHECKING:  #136 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #136 (line in Coconut source)
                    x = _coconut_sentinel  #136 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #136 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_match_check_0:  #136 (line in Coconut source)
                    x = _coconut_match_set_name_x  #136 (line in Coconut source)
                    if (defines)(x, "__renderFormValue__"):  #136 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__renderFormValue__"))()  #136 (line in Coconut source)
                    else:  #136 (line in Coconut source)
                        _coconut_match_check_0 = False  #136 (line in Coconut source)

            if not _coconut_match_check_0:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
                if TYPE_CHECKING:  #137 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #137 (line in Coconut source)
                    x = _coconut_sentinel  #137 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, (str, bytes)):  #137 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_0 = True  #137 (line in Coconut source)
                if _coconut_match_check_0:  #137 (line in Coconut source)
                    x = _coconut_match_set_name_x  #137 (line in Coconut source)

                    return _coconut_tail_call_of(_to_bytes)(x)  #137 (line in Coconut source)

            if not _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #138 (line in Coconut source)
                    x = _coconut_sentinel  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Just):  #138 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    x = _coconut_match_set_name_x  #138 (line in Coconut source)

                    try:  #138 (line in Coconut source)
                        _coconut_tre_check_0 = renderFormValue is _coconut_recursive_func_0  #138 (line in Coconut source)
                    except _coconut.NameError:  #138 (line in Coconut source)
                        _coconut_tre_check_0 = False  #138 (line in Coconut source)
                    if _coconut_tre_check_0:  #138 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #138 (line in Coconut source)
                        continue  #138 (line in Coconut source)
                    else:  #138 (line in Coconut source)
                        return _coconut_tail_call_of(renderFormValue)(x)  #138 (line in Coconut source)


            if not _coconut_match_check_0:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Nothing):  #139 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_0 = True  #139 (line in Coconut source)
                if _coconut_match_check_0:  #139 (line in Coconut source)

                    return b""  #139 (line in Coconut source)

            if not _coconut_match_check_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_sentinel  #140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_0 = True  #140 (line in Coconut source)
                _coconut_match_temp_7 = False  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)
                    _coconut_match_check_0 = False  #140 (line in Coconut source)
                    if not _coconut_match_check_0:  #140 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 0):  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #140 (line in Coconut source)
                            _coconut_match_temp_7 = True  #140 (line in Coconut source)

                    if not _coconut_match_check_0:  #140 (line in Coconut source)
                        if _coconut_match_temp_6 is None:  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)


                if _coconut_match_check_0:  #140 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_7):  #140 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def renderFormValue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)

                    return b""  #140 (line in Coconut source)

            if not _coconut_match_check_0:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #141 (line in Coconut source)
                    x = _coconut_sentinel  #141 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #141 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, (int, float)):  #141 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_match_check_0:  #141 (line in Coconut source)
                    x = _coconut_match_set_name_x  #141 (line in Coconut source)

                    return _coconut_tail_call_of(show(x).encode)()  #141 (line in Coconut source)

            if not _coconut_match_check_0:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
                if TYPE_CHECKING:  #142 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #142 (line in Coconut source)
                    x = _coconut_sentinel  #142 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    x = _coconut_match_set_name_x  #142 (line in Coconut source)

                    return _coconut_tail_call_of(_raise_no_value)(x)  #142 (line in Coconut source)



            if _coconut_match_check_0 is False:  #129 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def renderFormValue:', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)
            return None  #129 (line in Coconut source)

    _coconut_recursive_func_0 = renderFormValue  #129 (line in Coconut source)



def _raise_no_value(x: T.Any) -> T.NoReturn:  #145 (line in Coconut source)
    raise TypeError(f"no instance of FormValue for {type(x).__name__}: {x!r}")  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_no_value)  #145 (line in Coconut source)


class FormParam(_coconut.typing.NamedTuple("FormParam", [("name", '_coconut.typing.Union[bytes, str]'), ("value", 'T.Any')])):  #149 (line in Coconut source)
    """
    data FormParam where (:=) :: FormValue v => ByteString -> v -> FormParam
    -- a field of a form. (A pair will do, and so will a mapping for a whole form.)
    """  #153 (line in Coconut source)

    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('name', 'value')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        name: _coconut.typing.Union[bytes, str]  #149 (line in Coconut source)
        value: T.Any  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)

    def __show__(self) -> str:  #155 (line in Coconut source)
        return f"{show(_to_bytes(self.name))} := {show(renderFormValue(self.value))}"  #155 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #155 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def _sent_as(content_type: ContentType, contents: bytes, req: Request) -> IO[Request]:  #158 (line in Coconut source)
    return _coconut_tail_call_of(_with_payload)(content_type, RequestBodyBS(contents), req)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sent_as)  #158 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _with_payload(content_type: ContentType, body: RequestBody, req: Request) -> IO[Request]:  #162 (line in Coconut source)
    """The body, with its type unless another was asked for."""  #163 (line in Coconut source)
    _coconut_where_has_type_0 = any((name == hContentType for name, _value in req.requestHeaders))  #165 (line in Coconut source)
    _coconut_where_headers_0 = req.requestHeaders if _coconut_where_has_type_0 else [(hContentType, content_type), *req.requestHeaders]  #166 (line in Coconut source)


    return _coconut_tail_call_of(IO.__pure__)(req._replace(requestBody=body, requestHeaders=_coconut_where_headers_0))  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_payload)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _form(fields: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])], req: Request) -> IO[Request]:  #169 (line in Coconut source)
    _coconut_where_rendered_0 = [(_to_bytes(name), renderFormValue(value)) for name, value in fields]  #171 (line in Coconut source)


#: what makes one form together with others
    return _coconut_tail_call_of(IO.__pure__)(urlEncodedBody(_coconut_where_rendered_0, req)._replace(method=req.method))  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form)  #169 (line in Coconut source)


_FORM_PARTS = (tuple, FormParam)  #175 (line in Coconut source)


if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def putPayload(x: T.Any, req: Request) -> IO[Request]:  #178 (line in Coconut source)
        """
    class Putable a where putPayload :: a -> Request -> IO Request
    -- puts something in a request: a pair, a FormParam, a mapping, or a list
    --  of the first two for a form; a Part or a list of them for one with
    --  files; bytes; one of Aeson's Values (such as toJSON gives); or a Raw.
    --  Another type can define __putPayload__(self, req).
    """  #178 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('0 x, req', {"x": 'T.Any', "req": 'Request', "return": 'IO[Request]'})  #185 (line in Coconut source)
    def putPayload(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """
    class Putable a where putPayload :: a -> Request -> IO Request
    -- puts something in a request: a pair, a FormParam, a mapping, or a list
    --  of the first two for a form; a Part or a list of them for one with
    --  files; bytes; one of Aeson's Values (such as toJSON gives); or a Raw.
    --  Another type can define __putPayload__(self, req).
    """  #178 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #178 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #178 (line in Coconut source)
        while True:  #178 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #178 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #178 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #178 (line in Coconut source)
            if not _coconut_match_check_1:  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
                if TYPE_CHECKING:  #187 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #187 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #187 (line in Coconut source)
                    x = _coconut_sentinel  #187 (line in Coconut source)
                    req = _coconut_sentinel  #187 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #187 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #187 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #187 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_11  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_1 = True  #187 (line in Coconut source)
                if _coconut_match_check_1:  #187 (line in Coconut source)
                    x = _coconut_match_set_name_x  #187 (line in Coconut source)
                    req = _coconut_match_set_name_req  #187 (line in Coconut source)
                    if (defines)(x, "__putPayload__"):  #187 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__putPayload__"))(req)  #187 (line in Coconut source)
                    else:  #187 (line in Coconut source)
                        _coconut_match_check_1 = False  #187 (line in Coconut source)

            if not _coconut_match_check_1:  #188 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
                if TYPE_CHECKING:  #188 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #188 (line in Coconut source)
                    _coconut_match_set_name_content_type = _coconut_sentinel  #188 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_sentinel  #188 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #188 (line in Coconut source)
                    content_type = _coconut_sentinel  #188 (line in Coconut source)
                    body = _coconut_sentinel  #188 (line in Coconut source)
                    req = _coconut_sentinel  #188 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #188 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #188 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Raw):  #188 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Raw and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Raw, 'Raw', 2)  #188 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_13  #188 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #188 (line in Coconut source)
                            _coconut_match_set_name_content_type = _coconut_match_temp_14[0]  #188 (line in Coconut source)
                            _coconut_match_set_name_body = _coconut_match_temp_14[1]  #188 (line in Coconut source)
                            if not _coconut_match_kwargs:  #188 (line in Coconut source)
                                _coconut_match_check_1 = True  #188 (line in Coconut source)
                if _coconut_match_check_1:  #188 (line in Coconut source)
                    content_type = _coconut_match_set_name_content_type  #188 (line in Coconut source)
                    body = _coconut_match_set_name_body  #188 (line in Coconut source)
                    req = _coconut_match_set_name_req  #188 (line in Coconut source)

                    return _coconut_tail_call_of(_with_payload)(content_type, body, req)  #188 (line in Coconut source)

            if not _coconut_match_check_1:  #189 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
                if TYPE_CHECKING:  #189 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #189 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #189 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #189 (line in Coconut source)
                    x = _coconut_sentinel  #189 (line in Coconut source)
                    req = _coconut_sentinel  #189 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #189 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, bytes):  #189 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #189 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_16  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_1 = True  #189 (line in Coconut source)
                if _coconut_match_check_1:  #189 (line in Coconut source)
                    x = _coconut_match_set_name_x  #189 (line in Coconut source)
                    req = _coconut_match_set_name_req  #189 (line in Coconut source)

                    return _coconut_tail_call_of(_sent_as)(b"application/octet-stream", x, req)  #189 (line in Coconut source)

            if not _coconut_match_check_1:  #190 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
                if TYPE_CHECKING:  #190 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #190 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #190 (line in Coconut source)
                    x = _coconut_sentinel  #190 (line in Coconut source)
                    req = _coconut_sentinel  #190 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #190 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #190 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, Value):  #190 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #190 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_18  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)
                if _coconut_match_check_1:  #190 (line in Coconut source)
                    x = _coconut_match_set_name_x  #190 (line in Coconut source)
                    req = _coconut_match_set_name_req  #190 (line in Coconut source)

                    return _coconut_tail_call_of(_sent_as)(b"application/json", encode(x), req)  #190 (line in Coconut source)

            if not _coconut_match_check_1:  #191 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
                if TYPE_CHECKING:  #191 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #191 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #191 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #191 (line in Coconut source)
                    x = _coconut_sentinel  #191 (line in Coconut source)
                    req = _coconut_sentinel  #191 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #191 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_19, Part):  #191 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #191 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_20  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_1 = True  #191 (line in Coconut source)
                if _coconut_match_check_1:  #191 (line in Coconut source)
                    x = _coconut_match_set_name_x  #191 (line in Coconut source)
                    req = _coconut_match_set_name_req  #191 (line in Coconut source)

                    try:  #191 (line in Coconut source)
                        _coconut_tre_check_0 = putPayload is _coconut_recursive_func_1  #191 (line in Coconut source)
                    except _coconut.NameError:  #191 (line in Coconut source)
                        _coconut_tre_check_0 = False  #191 (line in Coconut source)
                    if _coconut_tre_check_0:  #191 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1([x,], req)  #191 (line in Coconut source)
                        continue  #191 (line in Coconut source)
                    else:  #191 (line in Coconut source)
                        return _coconut_tail_call_of(putPayload)([x,], req)  #191 (line in Coconut source)


            if not _coconut_match_check_1:  #192 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
                if TYPE_CHECKING:  #192 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #192 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #192 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #192 (line in Coconut source)
                    x = _coconut_sentinel  #192 (line in Coconut source)
                    req = _coconut_sentinel  #192 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #192 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, T.Mapping):  #192 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #192 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_22  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_1 = True  #192 (line in Coconut source)
                if _coconut_match_check_1:  #192 (line in Coconut source)
                    x = _coconut_match_set_name_x  #192 (line in Coconut source)
                    req = _coconut_match_set_name_req  #192 (line in Coconut source)

                    return _coconut_tail_call_of(_form)(x.items(), req)  #192 (line in Coconut source)

            if not _coconut_match_check_1:  #193 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
                if TYPE_CHECKING:  #193 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #193 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #193 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #193 (line in Coconut source)
                    x = _coconut_sentinel  #193 (line in Coconut source)
                    req = _coconut_sentinel  #193 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #193 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, FormParam):  #193 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #193 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_24  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_1 = True  #193 (line in Coconut source)
                if _coconut_match_check_1:  #193 (line in Coconut source)
                    x = _coconut_match_set_name_x  #193 (line in Coconut source)
                    req = _coconut_match_set_name_req  #193 (line in Coconut source)

                    return _coconut_tail_call_of(_form)([x,], req)  #193 (line in Coconut source)

            if not _coconut_match_check_1:  #194 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #194 (line in Coconut source)
                    x = _coconut_sentinel  #194 (line in Coconut source)
                    req = _coconut_sentinel  #194 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #194 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #194 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #194 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_26  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_1 = True  #194 (line in Coconut source)
                if _coconut_match_check_1:  #194 (line in Coconut source)
                    x = _coconut_match_set_name_x  #194 (line in Coconut source)
                    req = _coconut_match_set_name_req  #194 (line in Coconut source)
                    if _is_plain_tuple(x) and len(x) == 2 and (isinstance)(x[0], (str, bytes)):  #194 (line in Coconut source)

                        return _coconut_tail_call_of(_form)([x,], req)  #194 (line in Coconut source)
                    else:  #194 (line in Coconut source)
                        _coconut_match_check_1 = False  #194 (line in Coconut source)

            if not _coconut_match_check_1:  #195 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
                if TYPE_CHECKING:  #195 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #195 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #195 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #195 (line in Coconut source)
                    x = _coconut_sentinel  #195 (line in Coconut source)
                    req = _coconut_sentinel  #195 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #195 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #195 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_27, (list, tuple)):  #195 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27  #195 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_28  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_1 = True  #195 (line in Coconut source)
                if _coconut_match_check_1:  #195 (line in Coconut source)
                    x = _coconut_match_set_name_x  #195 (line in Coconut source)
                    req = _coconut_match_set_name_req  #195 (line in Coconut source)
                    if x and all(((isinstance)(part, Part) for part in x)):  #195 (line in Coconut source)

                        return _coconut_tail_call_of((fmap))(_coconut.operator.methodcaller("_replace", method=req.method), formDataBody(x, req))  #196 (line in Coconut source)
                    else:  #195 (line in Coconut source)
                        _coconut_match_check_1 = False  #195 (line in Coconut source)

            if not _coconut_match_check_1:  #197 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #197 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_sentinel  #197 (line in Coconut source)
                    x = _coconut_sentinel  #197 (line in Coconut source)
                    req = _coconut_sentinel  #197 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #197 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #197 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_29, (list, tuple)):  #197 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29  #197 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_30  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_1 = True  #197 (line in Coconut source)
                if _coconut_match_check_1:  #197 (line in Coconut source)
                    x = _coconut_match_set_name_x  #197 (line in Coconut source)
                    req = _coconut_match_set_name_req  #197 (line in Coconut source)
                    if all(((isinstance)(field, _FORM_PARTS) for field in x)):  #197 (line in Coconut source)

                        return _coconut_tail_call_of(_form)(x, req)  #197 (line in Coconut source)
                    else:  #197 (line in Coconut source)
                        _coconut_match_check_1 = False  #197 (line in Coconut source)

            if not _coconut_match_check_1:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
                if TYPE_CHECKING:  #198 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #198 (line in Coconut source)
                    x = _coconut_sentinel  #198 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #198 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_1 = True  #198 (line in Coconut source)
                if _coconut_match_check_1:  #198 (line in Coconut source)
                    x = _coconut_match_set_name_x  #198 (line in Coconut source)

                    return _coconut_tail_call_of(_raise_no_payload)(x)  #198 (line in Coconut source)



            if _coconut_match_check_1 is False:  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def putPayload:', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
            return None  #178 (line in Coconut source)

    _coconut_recursive_func_1 = putPayload  #178 (line in Coconut source)



def _raise_no_payload(x: T.Any) -> T.NoReturn:  #201 (line in Coconut source)
    raise TypeError(  #202 (line in Coconut source)
        f"can't send a value of type {type(x).__name__}: use bytes, a form, Parts, or JSON, such as from toJSON")  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_no_payload)  #201 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def postPayload(x: T.Any, req: Request) -> IO[Request]:  #207 (line in Coconut source)
    """
    class Postable a where postPayload :: a -> Request -> IO Request
    -- putPayload, unless the type defines __postPayload__
    """  #211 (line in Coconut source)
    if (defines)(x, "__postPayload__"):  #212 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__postPayload__"))(req)  #212 (line in Coconut source)
    return _coconut_tail_call_of(putPayload)(x, req)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postPayload)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def patchPayload(x: T.Any, req: Request) -> IO[Request]:  #215 (line in Coconut source)
    """
    class Patchable a where patchPayload :: a -> Request -> IO Request
    -- putPayload, unless the type defines __patchPayload__
    """  #219 (line in Coconut source)
    if (defines)(x, "__patchPayload__"):  #220 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__patchPayload__"))(req)  #220 (line in Coconut source)
    return _coconut_tail_call_of(putPayload)(x, req)  #220 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patchPayload)  #215 (line in Coconut source)


class JSONError(Exception):  #226 (line in Coconut source)
    """
    newtype JSONError = JSONError String
    -- a response that isn't the JSON that was wanted
    """  #230 (line in Coconut source)


class Link(_coconut.typing.NamedTuple("Link", [("linkURL", 'bytes'), ("linkParams", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]')])):  #233 (line in Coconut source)
    """
    data Link = Link {linkURL :: ByteString, linkParams :: [(ByteString, ByteString)]}
    -- from a response's Link header, such as to the next page
    """  #237 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('linkURL', 'linkParams')  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        linkURL: bytes  #233 (line in Coconut source)
        linkParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (linkURL, linkParams,) = _coconut.data_field_getters(2)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    __record_syntax__ = True  #238 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('linkURL', 'linkParams'))  #238 (line in Coconut source)

_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #241 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #250 (line in Coconut source)
if TYPE_CHECKING:  #241 (line in Coconut source)
    class _coconut_data_fields_CacheEntry(_coconut.typing.Tuple['UTCTime', 'Maybe[UTCTime]', 'Response[_coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #241 (line in Coconut source)
        __match_args__ = ('entryCreated', 'entryExpires', 'entryResponse')  #241 (line in Coconut source)
        def __new__(cls, entryCreated: 'UTCTime', entryExpires: 'Maybe[UTCTime]', entryResponse: 'Response[_coconut_typevar_B_0]'):  #241 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #241 (line in Coconut source)
        @_coconut.property  #241 (line in Coconut source)
        def entryCreated(self) -> 'UTCTime':  #241 (line in Coconut source)
            raise _coconut.NotImplementedError()  #241 (line in Coconut source)
        @_coconut.property  #241 (line in Coconut source)
        def entryExpires(self) -> 'Maybe[UTCTime]':  #241 (line in Coconut source)
            raise _coconut.NotImplementedError()  #241 (line in Coconut source)
        @_coconut.property  #241 (line in Coconut source)
        def entryResponse(self) -> 'Response[_coconut_typevar_B_0]':  #241 (line in Coconut source)
            raise _coconut.NotImplementedError()  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    class _coconut_data_fields_CacheEntry(_coconut.typing.NamedTuple("CacheEntry", [("entryCreated", 'UTCTime'), ("entryExpires", 'Maybe[UTCTime]'), ("entryResponse", 'Response[_coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #241 (line in Coconut source)
        __slots__ = ()  #241 (line in Coconut source)
class CacheEntry(_coconut_data_fields_CacheEntry[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_B_0]):  #241 (line in Coconut source)
    """
    data CacheEntry body = CacheEntry {
        entryCreated :: UTCTime, entryExpires :: Maybe UTCTime, entryResponse :: Response body
    }
    """  #246 (line in Coconut source)

    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('entryCreated', 'entryExpires', 'entryResponse')  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        entryCreated: UTCTime  #241 (line in Coconut source)
        entryExpires: Maybe[UTCTime]  #241 (line in Coconut source)
        entryResponse: Response[_coconut_typevar_B_0]  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entryCreated, entryExpires, entryResponse,) = _coconut.data_field_getters(3)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)

    def __show__(self) -> str:  #248 (line in Coconut source)
        return "CacheEntry"  #248 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> CacheEntry[_coconut_typevar_C_0]:  #250 (line in Coconut source)
        return CacheEntry(  #250 (line in Coconut source)
            self.entryCreated, self.entryExpires, self.entryResponse.__fmap__(func))  #251 (line in Coconut source)


# Running requests:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entryCreated', 'entryExpires', 'entryResponse'))  #250 (line in Coconut source)

class Req(_coconut.typing.NamedTuple("Req", [("reqManager", 'Mgr'), ("reqRequest", 'Request')])):  #258 (line in Coconut source)
    """
    data Req = Req Mgr Request
    -- a request that's ready to be sent
    """  #262 (line in Coconut source)


    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('reqManager', 'reqRequest')  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        reqManager: Mgr  #258 (line in Coconut source)
        reqRequest: Request  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reqManager, reqRequest,) = _coconut.data_field_getters(2)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reqManager', 'reqRequest'))  #258 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def reqURL(req: Req) -> bytes:  #265 (line in Coconut source)
    """
    reqURL :: Req -> ByteString
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(show(getUri(req.reqRequest)).encode)()  #269 (line in Coconut source)


#: type Run body = Req -> IO (Response body)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reqURL)  #265 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #273 (line in Coconut source)
if TYPE_CHECKING:  #273 (line in Coconut source)
    Run = _coconut.TypeAliasType("Run", '_coconut.typing.Callable[[Req], IO[Response[_coconut_typevar_B_1]]]', type_params=(_coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    Run = _coconut_type_alias('Run', '_coconut.typing.Callable[[Req], IO[Response[_coconut_typevar_B_1]]]', _coconut.globals(), None, None, (_coconut_typevar_B_1,))  #273 (line in Coconut source)

#: type RunHistory body = Req -> IO (HistoriedResponse body)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #275 (line in Coconut source)
if TYPE_CHECKING:  #275 (line in Coconut source)
    RunHistory = _coconut.TypeAliasType("RunHistory", '_coconut.typing.Callable[[Req], IO[HistoriedResponse[_coconut_typevar_B_2]]]', type_params=(_coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    RunHistory = _coconut_type_alias('RunHistory', '_coconut.typing.Callable[[Req], IO[HistoriedResponse[_coconut_typevar_B_2]]]', _coconut.globals(), None, None, (_coconut_typevar_B_2,))  #275 (line in Coconut source)



class Session(_coconut.typing.NamedTuple("Session", [("seshCookies", 'Maybe[IORef[CookieJar]]'), ("seshManager", 'Manager'), ("seshRun", '_coconut.typing.Callable[[T.Any, Run[T.Any]], Run[T.Any]]'), ("seshRunHistory", '_coconut.typing.Callable[[T.Any, RunHistory[T.Any]], RunHistory[T.Any]]')])):  #278 (line in Coconut source)
    """
    data Session = Session {seshCookies :: Maybe (IORef CookieJar), seshManager :: Manager, ...}
    -- what's shared between several requests: see Network.Wreq.Session
    """  #287 (line in Coconut source)

    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('seshCookies', 'seshManager', 'seshRun', 'seshRunHistory')  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        seshCookies: Maybe[IORef[CookieJar]]  #278 (line in Coconut source)
        seshManager: Manager  #278 (line in Coconut source)
        seshRun: _coconut.typing.Callable[[T.Any, Run[T.Any]], Run[T.Any]]  #278 (line in Coconut source)
        seshRunHistory: _coconut.typing.Callable[[T.Any, RunHistory[T.Any]], RunHistory[T.Any]]  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seshCookies, seshManager, seshRun, seshRunHistory,) = _coconut.data_field_getters(4)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)

    def __show__(self) -> str:  #289 (line in Coconut source)
        return "Session"  #289 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seshCookies', 'seshManager', 'seshRun', 'seshRunHistory'))  #289 (line in Coconut source)

__all__ = [  #292 (line in Coconut source)
    "AWSAuthVersion",  #293 (line in Coconut source)
    "Auth",  #294 (line in Coconut source)
    "Options",  #295 (line in Coconut source)
    "Raw",  #296 (line in Coconut source)
    "Payload",  #297 (line in Coconut source)
    "renderFormValue",  #298 (line in Coconut source)
    "FormParam",  #299 (line in Coconut source)
    "putPayload",  #300 (line in Coconut source)
    "postPayload",  #301 (line in Coconut source)
    "patchPayload",  #302 (line in Coconut source)
    "JSONError",  #303 (line in Coconut source)
    "Link",  #304 (line in Coconut source)
    "CacheEntry",  #305 (line in Coconut source)
    "Req",  #306 (line in Coconut source)
    "reqURL",  #307 (line in Coconut source)
    "Session"]  #308 (line in Coconut source)
