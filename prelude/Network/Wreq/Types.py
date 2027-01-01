#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7f366d0

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Network/Wreq/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq.Types: the types that Network.Wreq's functions take and give, and
what can be sent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_AWSAuthVersion = _coconut.class_named(_coconut_py_str('AWSAuthVersion'))(_coconut_union_AWSAuthVersion)  #49 (line in Coconut source)
class AWSv4(_coconut_union_AWSAuthVersion, _coconut.collections.namedtuple("AWSv4", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)



if TYPE_CHECKING:  #49 (line in Coconut source)
    AWSAuthVersion: _coconut.typing.TypeAlias = AWSv4  #49 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_Auth = _coconut.class_named(_coconut_py_str('Auth'))(_coconut_union_Auth)  #56 (line in Coconut source)
class BasicAuth(_coconut_union_Auth, _coconut.NamedTuple("BasicAuth", [("user", 'bytes'), ("password", 'bytes')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('user', 'password')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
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
class OAuth2Bearer(_coconut_union_Auth, _coconut.NamedTuple("OAuth2Bearer", [("token", 'bytes')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('token',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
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
class OAuth2Token(_coconut_union_Auth, _coconut.NamedTuple("OAuth2Token", [("token", 'bytes')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('token',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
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

class AWSAuth(_coconut_union_Auth, _coconut.NamedTuple("AWSAuth", [("version", 'AWSAuthVersion'), ("key", 'bytes'), ("secret", 'bytes'), ("sessionToken", 'Maybe[bytes]')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('version', 'key', 'secret', 'sessionToken')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        version: AWSAuthVersion  #71 (line in Coconut source)
        key: bytes  #71 (line in Coconut source)
        secret: bytes  #71 (line in Coconut source)
        sessionToken: Maybe[bytes]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, key, secret, sessionToken,) = _coconut.data_field_getters(4)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'key', 'secret', 'sessionToken'))  #71 (line in Coconut source)

class AWSFullAuth(_coconut_union_Auth, _coconut.NamedTuple("AWSFullAuth", [("version", 'AWSAuthVersion'), ("key", 'bytes'), ("secret", 'bytes'), ("sessionToken", 'Maybe[bytes]'), ("serviceAndRegion", 'Maybe[(_coconut.typing.Tuple[bytes, bytes])]')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('version', 'key', 'secret', 'sessionToken', 'serviceAndRegion')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        version: AWSAuthVersion  #78 (line in Coconut source)
        key: bytes  #78 (line in Coconut source)
        secret: bytes  #78 (line in Coconut source)
        sessionToken: Maybe[bytes]  #78 (line in Coconut source)
        serviceAndRegion: Maybe[(_coconut.typing.Tuple[bytes, bytes])]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, key, secret, sessionToken, serviceAndRegion,) = _coconut.data_field_getters(5)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'key', 'secret', 'sessionToken', 'serviceAndRegion'))  #78 (line in Coconut source)

class OAuth1(_coconut_union_Auth, _coconut.NamedTuple("OAuth1", [("consumerToken", 'bytes'), ("consumerSecret", 'bytes'), ("token", 'bytes'), ("secret", 'bytes')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('consumerToken', 'consumerSecret', 'token', 'secret')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        consumerToken: bytes  #86 (line in Coconut source)
        consumerSecret: bytes  #86 (line in Coconut source)
        token: bytes  #86 (line in Coconut source)
        secret: bytes  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (consumerToken, consumerSecret, token, secret,) = _coconut.data_field_getters(4)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('consumerToken', 'consumerSecret', 'token', 'secret'))  #86 (line in Coconut source)


# Options:


if TYPE_CHECKING:  #56 (line in Coconut source)
    Auth: _coconut.typing.TypeAlias = BasicAuth | OAuth2Bearer | OAuth2Token | AWSAuth | AWSFullAuth | OAuth1  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_Auth.__union_variants__ = (BasicAuth, OAuth2Bearer, OAuth2Token, AWSAuth, AWSFullAuth, OAuth1)  #56 (line in Coconut source)
    _coconut_union_Auth.__union__ = _coconut_union_Auth  #56 (line in Coconut source)
    Auth = _coconut_union_Auth  #56 (line in Coconut source)

class Options(_coconut.NamedTuple("Options", [("manager", 'Mgr'), ("proxy", 'Maybe[Proxy]'), ("auth", 'Maybe[Auth]'), ("headers", '_coconut.typing.Sequence[Header]'), ("params", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("redirects", 'int'), ("cookies", 'Maybe[CookieJar]'), ("checkResponse", 'Maybe[ResponseChecker]')])):  #92 (line in Coconut source)
    """
    data Options = Options {
        manager :: Mgr, proxy :: Maybe Proxy, auth :: Maybe Auth, headers :: [Header], params :: [(Text, Text)],
        redirects :: Int, cookies :: Maybe CookieJar, checkResponse :: Maybe ResponseChecker
    }
    -- change defaults with the lenses of the same names, or with _replace
    """  #108 (line in Coconut source)

    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('manager', 'proxy', 'auth', 'headers', 'params', 'redirects', 'cookies', 'checkResponse')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        manager: Mgr  #92 (line in Coconut source)
        proxy: Maybe[Proxy]  #92 (line in Coconut source)
        auth: Maybe[Auth]  #92 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]  #92 (line in Coconut source)
        params: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #92 (line in Coconut source)
        redirects: int  #92 (line in Coconut source)
        cookies: Maybe[CookieJar]  #92 (line in Coconut source)
        checkResponse: Maybe[ResponseChecker]  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (manager, proxy, auth, headers, params, redirects, cookies, checkResponse,) = _coconut.data_field_getters(8)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    def __new__(cls,  #92 (line in Coconut source)
        manager: Mgr=Left(tlsManagerSettings),  #93 (line in Coconut source)
        proxy: Maybe[Proxy]=nothing,  #94 (line in Coconut source)
        auth: Maybe[Auth]=nothing,  #95 (line in Coconut source)
        headers: _coconut.typing.Sequence[Header]=[(hUserAgent, b"haskell wreq"),],  #96 (line in Coconut source)
        params: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=[],  #97 (line in Coconut source)
        redirects: int=10,  #98 (line in Coconut source)
        cookies: Maybe[CookieJar]=Just(createCookieJar([])),  #99 (line in Coconut source)
        checkResponse: Maybe[ResponseChecker]=nothing):  #100 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (manager, proxy, auth, headers, params, redirects, cookies, checkResponse))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #92 (line in Coconut source)
        _field_defaults = {"manager": __new__.__defaults__[0], "proxy": __new__.__defaults__[1], "auth": __new__.__defaults__[2], "headers": __new__.__defaults__[3], "params": __new__.__defaults__[4], "redirects": __new__.__defaults__[5], "cookies": __new__.__defaults__[6], "checkResponse": __new__.__defaults__[7]}  #92 (line in Coconut source)

    def __show__(self) -> str:  #110 (line in Coconut source)
        _coconut_where_shown_0 = (  #115 (line in Coconut source)
            ("proxy", self.proxy),  #116 (line in Coconut source)
            ("auth", self.auth),  #117 (line in Coconut source)
            ("headers", self.headers),  #118 (line in Coconut source)
            ("params", self.params),  #119 (line in Coconut source)
            ("redirects", self.redirects),  #120 (line in Coconut source)
            ("cookies", self.cookies))  #121 (line in Coconut source)

        return ("Options { "  #111 (line in Coconut source)
            + ", ".join([f"{name} = {show(value)}" for name, value in _coconut_where_shown_0])  #112 (line in Coconut source)
            + " }")  #113 (line in Coconut source)


    @staticmethod  #124 (line in Coconut source)
    def __def__() -> Options:  #125 (line in Coconut source)
        return Options()  #125 (line in Coconut source)


    # What can be sent:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('manager', 'proxy', 'auth', 'headers', 'params', 'redirects', 'cookies', 'checkResponse'))  #125 (line in Coconut source)

class Raw(_coconut.NamedTuple("Raw", [("contentType", 'ContentType'), ("body", 'RequestBody')])):  #131 (line in Coconut source)
    """
    data Payload where Raw :: ContentType -> RequestBody -> Payload
    -- anything else
    """  #135 (line in Coconut source)


    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('contentType', 'body')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        contentType: ContentType  #131 (line in Coconut source)
        body: RequestBody  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType, body,) = _coconut.data_field_getters(2)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType', 'body'))  #131 (line in Coconut source)

Payload = Raw  #138 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def renderFormValue(x: T.Any) -> bytes:  #141 (line in Coconut source)
        """
    class FormValue a where renderFormValue :: a -> ByteString
    -- the value of a form's field: text, bytes, a number, or a Maybe of one,
    --  or () or None for an empty one. Another type can define __renderFormValue__.
    """  #141 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_x_0 = x  #148 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__renderFormValue__"):  #148 (line in Coconut source)
            return method(_coconut_case_x_0, "__renderFormValue__")()  #148 (line in Coconut source)
        _coconut_case_item_0 = x  #149 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #149 (line in Coconut source)
            return _to_bytes(_coconut_case_x_1)  #149 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #150 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #150 (line in Coconut source)
            return renderFormValue(_coconut_case_x_2)  #150 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #151 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #151 (line in Coconut source)
            return b""  #151 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #152 (line in Coconut source)
        if (_coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 0 or x is None):  #152 (line in Coconut source)
            return b""  #152 (line in Coconut source)
        _coconut_case_item_1 = x  #153 (line in Coconut source)
        if _coconut.bool():  #153 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #153 (line in Coconut source)
            return show(_coconut_case_x_3).encode()  #153 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #154 (line in Coconut source)
        return _raise_no_value(_coconut_case_x_4)  #154 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bytes'})  #141 (line in Coconut source)
    def renderFormValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """
    class FormValue a where renderFormValue :: a -> ByteString
    -- the value of a form's field: text, bytes, a number, or a Maybe of one,
    --  or () or None for an empty one. Another type can define __renderFormValue__.
    """  #141 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #141 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #141 (line in Coconut source)
        while True:  #141 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
            if not _coconut_match_check_0:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    x = _coconut_match_set_name_x  #148 (line in Coconut source)
                    if (defines)(x, "__renderFormValue__"):  #148 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__renderFormValue__"))()  #148 (line in Coconut source)
                    else:  #148 (line in Coconut source)
                        _coconut_match_check_0 = False  #148 (line in Coconut source)

            if not _coconut_match_check_0:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1, (str, bytes)):  #149 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    x = _coconut_match_set_name_x  #149 (line in Coconut source)

                    return _coconut_tail_call_of(_to_bytes)(x)  #149 (line in Coconut source)

            if not _coconut_match_check_0:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #150 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #150 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #150 (line in Coconut source)
                            if not _coconut_match_kwargs:  #150 (line in Coconut source)
                                _coconut_match_check_0 = True  #150 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #150 (line in Coconut source)
                            _coconut_match_check_0 = None  #150 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #150 (line in Coconut source)
                if _coconut_match_check_0:  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)

                    try:  #150 (line in Coconut source)
                        _coconut_tre_check_0 = renderFormValue is _coconut_recursive_func_0  #150 (line in Coconut source)
                    except _coconut.NameError:  #150 (line in Coconut source)
                        _coconut_tre_check_0 = False  #150 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #150 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #150 (line in Coconut source)
                        continue  #150 (line in Coconut source)
                    else:  #150 (line in Coconut source)
                        return _coconut_tail_call_of(renderFormValue)(x)  #150 (line in Coconut source)


            if not _coconut_match_check_0:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #151 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #151 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #151 (line in Coconut source)
                            if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                _coconut_match_check_0 = True  #151 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #151 (line in Coconut source)
                            _coconut_match_check_0 = None  #151 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #151 (line in Coconut source)
                if _coconut_match_check_0:  #151 (line in Coconut source)

                    return b""  #151 (line in Coconut source)

            if not _coconut_match_check_0:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_0 = True  #152 (line in Coconut source)
                _coconut_match_temp_7 = False  #152 (line in Coconut source)
                if _coconut_match_check_0:  #152 (line in Coconut source)
                    _coconut_match_check_0 = False  #152 (line in Coconut source)
                    if not _coconut_match_check_0:  #152 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #152 (line in Coconut source)
                            _coconut_match_temp_7 = True  #152 (line in Coconut source)

                    if not _coconut_match_check_0:  #152 (line in Coconut source)
                        if _coconut_match_temp_6 is None:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)

                if _coconut_match_check_0:  #152 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_7):  #152 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(() | None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)

                    return b""  #152 (line in Coconut source)

            if not _coconut_match_check_0:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_8, (int, float)):  #153 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
                if _coconut_match_check_0:  #153 (line in Coconut source)
                    x = _coconut_match_set_name_x  #153 (line in Coconut source)

                    return _coconut_tail_call_of(show(x).encode)()  #153 (line in Coconut source)

            if not _coconut_match_check_0:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_0 = True  #154 (line in Coconut source)
                if _coconut_match_check_0:  #154 (line in Coconut source)
                    x = _coconut_match_set_name_x  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_raise_no_value)(x)  #154 (line in Coconut source)



            if not _coconut_match_check_0:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def renderFormValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #141 (line in Coconut source)
            return None  #141 (line in Coconut source)

    _coconut_recursive_func_0 = renderFormValue  #141 (line in Coconut source)



def _raise_no_value(x: T.Any) -> T.NoReturn:  #157 (line in Coconut source)
    raise TypeError(f"no instance of FormValue for {type(x).__name__}: {x!r}")  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_no_value)  #157 (line in Coconut source)


class FormParam(_coconut.NamedTuple("FormParam", [("name", '_coconut.typing.Union[bytes, str]'), ("value", 'T.Any')])):  #161 (line in Coconut source)
    """
    data FormParam where (:=) :: FormValue v => ByteString -> v -> FormParam
    -- a field of a form. (A pair will do, and so will a mapping for a whole form.)
    """  #165 (line in Coconut source)

    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('name', 'value')  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        name: _coconut.typing.Union[bytes, str]  #161 (line in Coconut source)
        value: T.Any  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)

    def __show__(self) -> str:  #167 (line in Coconut source)
        return (f"{show(_to_bytes(self.name))} := {show(renderFormValue(self.value))}")  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #167 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def _sent_as(content_type: ContentType, contents: bytes, req: Request) -> IO[Request]:  #172 (line in Coconut source)
    return _coconut_tail_call_of(_with_payload)(content_type, RequestBodyBS(contents), req)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sent_as)  #172 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _with_payload(  #176 (line in Coconut source)
    content_type: ContentType,  #177 (line in Coconut source)
    body: RequestBody,  #178 (line in Coconut source)
    req: Request  #179 (line in Coconut source)
    ) -> IO[Request]:  #180 (line in Coconut source)
    """The body, with its type unless another was asked for."""  #181 (line in Coconut source)
    _coconut_where_has_type_0 = any((name == hContentType for name, _value in req.requestHeaders))  #183 (line in Coconut source)
    _coconut_where_headers_0 = (  #184 (line in Coconut source)
        req.requestHeaders  #185 (line in Coconut source)
        if  #186 (line in Coconut source)
        _coconut_where_has_type_0 else [(hContentType, content_type), *req.requestHeaders])  #187 (line in Coconut source)


    return _coconut_tail_call_of(IO.__pure__)(req._replace(requestBody=body, requestHeaders=_coconut_where_headers_0))  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_payload)  #176 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _form(fields: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])], req: Request) -> IO[Request]:  #191 (line in Coconut source)
    _coconut_where_rendered_0 = [(_to_bytes(name), renderFormValue(value)) for name, value in fields]  #193 (line in Coconut source)


    #: what makes one form together with others
    return _coconut_tail_call_of(IO.__pure__)(urlEncodedBody(_coconut_where_rendered_0, req)._replace(method=req.method))  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form)  #191 (line in Coconut source)


_FORM_PARTS = (tuple, FormParam)  #197 (line in Coconut source)


if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def putPayload(x: T.Any, req: Request) -> IO[Request]:  #200 (line in Coconut source)
        """
    class Putable a where putPayload :: a -> Request -> IO Request
    -- puts something in a request: a pair, a FormParam, a mapping, or a list
    --  of the first two for a form; a Part or a list of them for one with
    --  files; bytes; one of Aeson's Values (such as toJSON gives); or a Raw.
    --  Another type can define __putPayload__(self, req).
    """  #200 (line in Coconut source)

        _coconut_case_x_5 = x  #209 (line in Coconut source)
        if (defines)(_coconut_case_x_5, "__putPayload__"):  #209 (line in Coconut source)
            return method(_coconut_case_x_5, "__putPayload__")(req)  #209 (line in Coconut source)
        if _coconut.isinstance(x, Raw):  #210 (line in Coconut source)
            body = _coconut_sentinel  #210 (line in Coconut source)
            content_type = x.contentType  #210 (line in Coconut source)
            return _with_payload(content_type, body, req)  #210 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #211 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #211 (line in Coconut source)
            return _sent_as(b"application/octet-stream", _coconut_case_x_6, req)  #211 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #212 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #212 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #212 (line in Coconut source)
            return _sent_as(b"application/json", encode(_coconut_case_x_7), req)  #212 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Part, _coconut.typing.cast(Part, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #213 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #213 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #213 (line in Coconut source)
            return putPayload([_coconut_case_x_8,], req)  #213 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #214 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #214 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #214 (line in Coconut source)
            return _form(_coconut_case_x_9.items(), req)  #214 (line in Coconut source)
        if _coconut.isinstance(x, FormParam):  #215 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #215 (line in Coconut source)
            return _form([_coconut_case_x_10,], req)  #215 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #216 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_x_11) and len(_coconut_case_x_11) == 2 and (_coconut.isinstance)(_coconut_case_x_11[0], (str, bytes)):  #219 (line in Coconut source)
            return _form([_coconut_case_x_11,], req)  #220 (line in Coconut source)
        _coconut_case_item_2 = x  #221 (line in Coconut source)
        if _coconut.bool():  #224 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_case_x_12 and all(((isinstance)(part, Part) for part in _coconut_case_x_12)):  #224 (line in Coconut source)
                return (fmap)(_coconut.operator.methodcaller("_replace", method=req.method), formDataBody(_coconut_case_x_12, req))  #226 (line in Coconut source)
        _coconut_case_item_3 = x  #227 (line in Coconut source)
        if _coconut.bool():  #230 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #227 (line in Coconut source)
            if all(((isinstance)(field, _FORM_PARTS) for field in _coconut_case_x_13)):  #230 (line in Coconut source)
                return _form(_coconut_case_x_13, req)  #231 (line in Coconut source)
        _coconut_case_x_14 = _coconut_sentinel  #232 (line in Coconut source)
        return _raise_no_payload(_coconut_case_x_14)  #232 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 x, req', {"x": 'T.Any', "req": 'Request', "return": 'IO[Request]'})  #200 (line in Coconut source)
    def putPayload(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """
    class Putable a where putPayload :: a -> Request -> IO Request
    -- puts something in a request: a pair, a FormParam, a mapping, or a list
    --  of the first two for a form; a Part or a list of them for one with
    --  files; bytes; one of Aeson's Values (such as toJSON gives); or a Raw.
    --  Another type can define __putPayload__(self, req).
    """  #200 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #200 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #200 (line in Coconut source)
        while True:  #200 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #200 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
            if not _coconut_match_check_1:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #209 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #209 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #209 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_11  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_1 = True  #209 (line in Coconut source)
                if _coconut_match_check_1:  #209 (line in Coconut source)
                    x = _coconut_match_set_name_x  #209 (line in Coconut source)
                    req = _coconut_match_set_name_req  #209 (line in Coconut source)
                    if (defines)(x, "__putPayload__"):  #209 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__putPayload__"))(req)  #209 (line in Coconut source)
                    else:  #209 (line in Coconut source)
                        _coconut_match_check_1 = False  #209 (line in Coconut source)

            if not _coconut_match_check_1:  #210 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #210 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #210 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Raw):  #210 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Raw and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Raw, 'Raw', 2)  #210 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_13  #210 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #210 (line in Coconut source)
                            _coconut_match_set_name_content_type = _coconut_match_temp_14[0]  #210 (line in Coconut source)
                            _coconut_match_set_name_body = _coconut_match_temp_14[1]  #210 (line in Coconut source)
                            if not _coconut_match_kwargs:  #210 (line in Coconut source)
                                _coconut_match_check_1 = True  #210 (line in Coconut source)
                if _coconut_match_check_1:  #210 (line in Coconut source)
                    content_type = _coconut_match_set_name_content_type  #210 (line in Coconut source)
                    body = _coconut_match_set_name_body  #210 (line in Coconut source)
                    req = _coconut_match_set_name_req  #210 (line in Coconut source)

                    return _coconut_tail_call_of(_with_payload)(content_type, body, req)  #210 (line in Coconut source)

            if not _coconut_match_check_1:  #211 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #211 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #211 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_15, bytes):  #211 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #211 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_16  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_1 = True  #211 (line in Coconut source)
                if _coconut_match_check_1:  #211 (line in Coconut source)
                    x = _coconut_match_set_name_x  #211 (line in Coconut source)
                    req = _coconut_match_set_name_req  #211 (line in Coconut source)

                    return _coconut_tail_call_of(_sent_as)(b"application/octet-stream", x, req)  #211 (line in Coconut source)

            if not _coconut_match_check_1:  #212 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #212 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #212 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, Value):  #212 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #212 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_18  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_1 = True  #212 (line in Coconut source)
                if _coconut_match_check_1:  #212 (line in Coconut source)
                    x = _coconut_match_set_name_x  #212 (line in Coconut source)
                    req = _coconut_match_set_name_req  #212 (line in Coconut source)

                    return _coconut_tail_call_of(_sent_as)(b"application/json", encode(x), req)  #212 (line in Coconut source)

            if not _coconut_match_check_1:  #213 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #213 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #213 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_19, Part):  #213 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #213 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_20  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_1 = True  #213 (line in Coconut source)
                if _coconut_match_check_1:  #213 (line in Coconut source)
                    x = _coconut_match_set_name_x  #213 (line in Coconut source)
                    req = _coconut_match_set_name_req  #213 (line in Coconut source)

                    try:  #213 (line in Coconut source)
                        _coconut_tre_check_0 = putPayload is _coconut_recursive_func_1  #213 (line in Coconut source)
                    except _coconut.NameError:  #213 (line in Coconut source)
                        _coconut_tre_check_0 = False  #213 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #213 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1([x,], req)  #213 (line in Coconut source)
                        continue  #213 (line in Coconut source)
                    else:  #213 (line in Coconut source)
                        return _coconut_tail_call_of(putPayload)([x,], req)  #213 (line in Coconut source)


            if not _coconut_match_check_1:  #214 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #214 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #214 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, T.Mapping):  #214 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #214 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_22  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_1 = True  #214 (line in Coconut source)
                if _coconut_match_check_1:  #214 (line in Coconut source)
                    x = _coconut_match_set_name_x  #214 (line in Coconut source)
                    req = _coconut_match_set_name_req  #214 (line in Coconut source)

                    return _coconut_tail_call_of(_form)(x.items(), req)  #214 (line in Coconut source)

            if not _coconut_match_check_1:  #215 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #215 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #215 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_23, FormParam):  #215 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #215 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_24  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_1 = True  #215 (line in Coconut source)
                if _coconut_match_check_1:  #215 (line in Coconut source)
                    x = _coconut_match_set_name_x  #215 (line in Coconut source)
                    req = _coconut_match_set_name_req  #215 (line in Coconut source)

                    return _coconut_tail_call_of(_form)([x,], req)  #215 (line in Coconut source)

            if not _coconut_match_check_1:  #216 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (  #216 (line in Coconut source)
                    _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #216 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #216 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #216 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_26  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_1 = True  #216 (line in Coconut source)
                if _coconut_match_check_1:  #216 (line in Coconut source)
                    x = _coconut_match_set_name_x  #216 (line in Coconut source)
                    req = _coconut_match_set_name_req  #216 (line in Coconut source)
                    if _is_plain_tuple(x) and len(x) == 2 and (_coconut.isinstance)(x[0], (str, bytes)):  #219 (line in Coconut source)

                        return _coconut_tail_call_of(_form)([x,], req)  #220 (line in Coconut source)
                    else:  #219 (line in Coconut source)
                        _coconut_match_check_1 = False  #216 (line in Coconut source)

            if not _coconut_match_check_1:  #221 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #221 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #221 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_27, (list, tuple)):  #221 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27  #221 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_28  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_1 = True  #221 (line in Coconut source)
                if _coconut_match_check_1:  #221 (line in Coconut source)
                    x = _coconut_match_set_name_x  #221 (line in Coconut source)
                    req = _coconut_match_set_name_req  #221 (line in Coconut source)
                    if x and all(((isinstance)(part, Part) for part in x)):  #224 (line in Coconut source)

                        return _coconut_tail_call_of((fmap))(_coconut.operator.methodcaller("_replace", method=req.method), formDataBody(x, req))  #226 (line in Coconut source)
                    else:  #224 (line in Coconut source)
                        _coconut_match_check_1 = False  #221 (line in Coconut source)

            if not _coconut_match_check_1:  #227 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #227 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #227 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_29, (list, tuple)):  #227 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29  #227 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_30  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_1 = True  #227 (line in Coconut source)
                if _coconut_match_check_1:  #227 (line in Coconut source)
                    x = _coconut_match_set_name_x  #227 (line in Coconut source)
                    req = _coconut_match_set_name_req  #227 (line in Coconut source)
                    if all(((isinstance)(field, _FORM_PARTS) for field in x)):  #230 (line in Coconut source)

                        return _coconut_tail_call_of(_form)(x, req)  #231 (line in Coconut source)
                    else:  #230 (line in Coconut source)
                        _coconut_match_check_1 = False  #227 (line in Coconut source)

            if not _coconut_match_check_1:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #232 (line in Coconut source)
                    if not _coconut_match_kwargs:  #232 (line in Coconut source)
                        _coconut_match_check_1 = True  #232 (line in Coconut source)
                if _coconut_match_check_1:  #232 (line in Coconut source)
                    x = _coconut_match_set_name_x  #232 (line in Coconut source)

                    return _coconut_tail_call_of(_raise_no_payload)(x)  #232 (line in Coconut source)



            if _coconut_match_check_1 is False:  #200 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def putPayload', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)
            return None  #200 (line in Coconut source)

    _coconut_recursive_func_1 = putPayload  #200 (line in Coconut source)



def _raise_no_payload(x: T.Any) -> T.NoReturn:  #235 (line in Coconut source)
    raise TypeError(  #236 (line in Coconut source)
        f"can't send a value of type {type(x).__name__}: use bytes, a form, Parts, or JSON, such as from toJSON")  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_no_payload)  #235 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def postPayload(x: T.Any, req: Request) -> IO[Request]:  #241 (line in Coconut source)
    """
    class Postable a where postPayload :: a -> Request -> IO Request
    -- putPayload, unless the type defines __postPayload__
    """  #245 (line in Coconut source)
    if (defines)(x, "__postPayload__"):  #248 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__postPayload__"))(req)  #247 (line in Coconut source)
    return _coconut_tail_call_of(putPayload)(x, req)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postPayload)  #241 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def patchPayload(x: T.Any, req: Request) -> IO[Request]:  #253 (line in Coconut source)
    """
    class Patchable a where patchPayload :: a -> Request -> IO Request
    -- putPayload, unless the type defines __patchPayload__
    """  #257 (line in Coconut source)
    if (defines)(x, "__patchPayload__"):  #260 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__patchPayload__"))(req)  #259 (line in Coconut source)
    return _coconut_tail_call_of(putPayload)(x, req)  #261 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patchPayload)  #253 (line in Coconut source)


class JSONError(Exception):  #268 (line in Coconut source)
    """
    newtype JSONError = JSONError String
    -- a response that isn't the JSON that was wanted
    """  #272 (line in Coconut source)


class Link(_coconut.NamedTuple("Link", [("linkURL", 'bytes'), ("linkParams", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]')])):  #275 (line in Coconut source)
    """
    data Link = Link {linkURL :: ByteString, linkParams :: [(ByteString, ByteString)]}
    -- from a response's Link header, such as to the next page
    """  #279 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ('linkURL', 'linkParams')  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        linkURL: bytes  #275 (line in Coconut source)
        linkParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (linkURL, linkParams,) = _coconut.data_field_getters(2)  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)
    __record_syntax__ = True  #280 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('linkURL', 'linkParams'))  #280 (line in Coconut source)

_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #283 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #296 (line in Coconut source)
if TYPE_CHECKING:  #283 (line in Coconut source)
    class _coconut_data_fields_CacheEntry(_coconut.typing.Tuple['UTCTime', 'Maybe[UTCTime]', 'Response[_coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #283 (line in Coconut source)
        __match_args__ = ('entryCreated', 'entryExpires', 'entryResponse')  #283 (line in Coconut source)
        def __new__(cls,  #283 (line in Coconut source)
            entryCreated: 'UTCTime',  #284 (line in Coconut source)
            entryExpires: 'Maybe[UTCTime]',  #285 (line in Coconut source)
            entryResponse: 'Response[_coconut_typevar_B_0]'):  #286 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #283 (line in Coconut source)
        @_coconut.property  #283 (line in Coconut source)
        def entryCreated(self) -> 'UTCTime':  #283 (line in Coconut source)
            raise _coconut.NotImplementedError()  #283 (line in Coconut source)
        @_coconut.property  #283 (line in Coconut source)
        def entryExpires(self) -> 'Maybe[UTCTime]':  #283 (line in Coconut source)
            raise _coconut.NotImplementedError()  #283 (line in Coconut source)
        @_coconut.property  #283 (line in Coconut source)
        def entryResponse(self) -> 'Response[_coconut_typevar_B_0]':  #283 (line in Coconut source)
            raise _coconut.NotImplementedError()  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    class _coconut_data_fields_CacheEntry(_coconut.NamedTuple("CacheEntry", [("entryCreated", 'UTCTime'), ("entryExpires", 'Maybe[UTCTime]'), ("entryResponse", 'Response[_coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #283 (line in Coconut source)
        __slots__ = ()  #283 (line in Coconut source)
class CacheEntry(_coconut_data_fields_CacheEntry[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_B_0]):  #283 (line in Coconut source)
    """
    data CacheEntry body = CacheEntry {
        entryCreated :: UTCTime, entryExpires :: Maybe UTCTime, entryResponse :: Response body
    }
    """  #292 (line in Coconut source)

    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('entryCreated', 'entryExpires', 'entryResponse')  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        entryCreated: UTCTime  #283 (line in Coconut source)
        entryExpires: Maybe[UTCTime]  #283 (line in Coconut source)
        entryResponse: Response[_coconut_typevar_B_0]  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entryCreated, entryExpires, entryResponse,) = _coconut.data_field_getters(3)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)

    def __show__(self) -> str:  #294 (line in Coconut source)
        return "CacheEntry"  #294 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> CacheEntry[_coconut_typevar_C_0]:  #296 (line in Coconut source)
        return CacheEntry(  #296 (line in Coconut source)
            self.entryCreated, self.entryExpires, self.entryResponse.__fmap__(func))  #297 (line in Coconut source)


    # Running requests:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entryCreated', 'entryExpires', 'entryResponse'))  #296 (line in Coconut source)

class Req(_coconut.NamedTuple("Req", [("reqManager", 'Mgr'), ("reqRequest", 'Request')])):  #304 (line in Coconut source)
    """
    data Req = Req Mgr Request
    -- a request that's ready to be sent
    """  #308 (line in Coconut source)


    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ('reqManager', 'reqRequest')  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        reqManager: Mgr  #304 (line in Coconut source)
        reqRequest: Request  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reqManager, reqRequest,) = _coconut.data_field_getters(2)  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reqManager', 'reqRequest'))  #304 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def reqURL(req: Req) -> bytes:  #311 (line in Coconut source)
    """
    reqURL :: Req -> ByteString
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(show(getUri(req.reqRequest)).encode)()  #315 (line in Coconut source)


#: type Run body = Req -> IO (Response body)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reqURL)  #311 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #319 (line in Coconut source)
if TYPE_CHECKING:  #319 (line in Coconut source)
    Run = _coconut.TypeAliasType("Run", '_coconut.typing.Callable[[Req], IO[Response[_coconut_typevar_B_1]]]', type_params=(_coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #319 (line in Coconut source)
else:  #319 (line in Coconut source)
    Run = _coconut_type_alias('Run', '_coconut.typing.Callable[[Req], IO[Response[_coconut_typevar_B_1]]]', _coconut.globals(), None, None, (_coconut_typevar_B_1,))  #319 (line in Coconut source)

#: type RunHistory body = Req -> IO (HistoriedResponse body)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #321 (line in Coconut source)
if TYPE_CHECKING:  #321 (line in Coconut source)
    RunHistory = _coconut.TypeAliasType("RunHistory", '_coconut.typing.Callable[[Req], IO[HistoriedResponse[_coconut_typevar_B_2]]]', type_params=(_coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #321 (line in Coconut source)
else:  #321 (line in Coconut source)
    RunHistory = _coconut_type_alias('RunHistory', '_coconut.typing.Callable[[Req], IO[HistoriedResponse[_coconut_typevar_B_2]]]', _coconut.globals(), None, None, (_coconut_typevar_B_2,))  #321 (line in Coconut source)



class Session(_coconut.NamedTuple("Session", [("seshCookies", 'Maybe[IORef[CookieJar]]'), ("seshManager", 'Manager'), ("seshRun", '_coconut.typing.Callable[[T.Any, Run[T.Any]], Run[T.Any]]'), ("seshRunHistory", '_coconut.typing.Callable[[T.Any, RunHistory[T.Any]], RunHistory[T.Any]]')])):  #324 (line in Coconut source)
    """
    data Session = Session {seshCookies :: Maybe (IORef CookieJar), seshManager :: Manager, ...}
    -- what's shared between several requests: see Network.Wreq.Session
    """  #333 (line in Coconut source)

    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ('seshCookies', 'seshManager', 'seshRun', 'seshRunHistory')  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        seshCookies: Maybe[IORef[CookieJar]]  #324 (line in Coconut source)
        seshManager: Manager  #324 (line in Coconut source)
        seshRun: _coconut.typing.Callable[[T.Any, Run[T.Any]], Run[T.Any]]  #324 (line in Coconut source)
        seshRunHistory: _coconut.typing.Callable[[T.Any, RunHistory[T.Any]], RunHistory[T.Any]]  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seshCookies, seshManager, seshRun, seshRunHistory,) = _coconut.data_field_getters(4)  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)

    def __show__(self) -> str:  #335 (line in Coconut source)
        return "Session"  #335 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seshCookies', 'seshManager', 'seshRun', 'seshRunHistory'))  #335 (line in Coconut source)

__all__ = [  #338 (line in Coconut source)
    "AWSAuthVersion",  #339 (line in Coconut source)
    "Auth",  #340 (line in Coconut source)
    "Options",  #341 (line in Coconut source)
    "Raw",  #342 (line in Coconut source)
    "Payload",  #343 (line in Coconut source)
    "renderFormValue",  #344 (line in Coconut source)
    "FormParam",  #345 (line in Coconut source)
    "putPayload",  #346 (line in Coconut source)
    "postPayload",  #347 (line in Coconut source)
    "patchPayload",  #348 (line in Coconut source)
    "JSONError",  #349 (line in Coconut source)
    "Link",  #350 (line in Coconut source)
    "CacheEntry",  #351 (line in Coconut source)
    "Req",  #352 (line in Coconut source)
    "reqURL",  #353 (line in Coconut source)
    "Session"]  #354 (line in Coconut source)
