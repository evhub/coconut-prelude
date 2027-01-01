#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b4c0f96

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/Cors.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.Cors (the wai-cors package): letting other sites' pages
use this one.

    simpleCors      # a Middleware: any site can read anything (but not as whoever's logged in)

    cors(const(Just(simpleCorsResourcePolicy._replace(
        corsOrigins=Just(([b"https://example.com"], True)),
        corsMethods=[b"GET", b"POST", b"PUT"],
        corsRequestHeaders=["Content-Type"],
    ))))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import either  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #28 (line in Coconut source)
from prelude.Data.List import lookup  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status400  #31 (line in Coconut source)
from prelude.Network.Wai import Application  #32 (line in Coconut source)
from prelude.Network.Wai import Middleware  #32 (line in Coconut source)
from prelude.Network.Wai import Request  #32 (line in Coconut source)
from prelude.Network.Wai import Response  #32 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #32 (line in Coconut source)
from prelude.Network.Wai import mapResponseHeaders  #32 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #32 (line in Coconut source)


#: type Origin = ByteString
#: -- such as b"https://example.com"
if TYPE_CHECKING:  #45 (line in Coconut source)
    Origin = _coconut.TypeAliasType("Origin", 'bytes')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    Origin = _coconut_type_alias('Origin', 'bytes', _coconut.globals())  #45 (line in Coconut source)


#: simpleHeaders :: [HeaderName]
#: -- what can be sent without being allowed to (though Content-Type can only
#: --  be one of simpleContentTypes)
simpleHeaders: _coconut.typing.Sequence[HeaderName] = (  #50 (line in Coconut source)
    (list)(  #53 (line in Coconut source)
    (map)(mk, [b"Accept", b"Accept-Language", b"Content-Language", b"Content-Type"])))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)

#: simpleResponseHeaders :: [HeaderName]
simpleResponseHeaders: _coconut.typing.Sequence[HeaderName] = (  #57 (line in Coconut source)
    (list)(  #67 (line in Coconut source)
    (map)(mk, [b"Cache-Control", b"Content-Language", b"Content-Type", b"Expires", b"Last-Modified", b"Pragma"])))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)

#: simpleContentTypes :: [CI ByteString]
simpleContentTypes: _coconut.typing.Sequence[HeaderName] = (  #71 (line in Coconut source)
    (list)(  #74 (line in Coconut source)
    (map)(mk, [b"application/x-www-form-urlencoded", b"multipart/form-data", b"text/plain"])))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: simpleMethods :: [Method]
simpleMethods: _coconut.typing.Sequence[bytes] = [b"GET", b"HEAD", b"POST"]  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def isSimple(method: bytes, headers: _coconut.typing.Sequence[Header]) -> bool:  #81 (line in Coconut source)
    """
    isSimple :: Method -> RequestHeaders -> Bool
    """  #84 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        return method in simpleMethods and all((name in simpleHeaders for name, _value in headers)) and (  #85 (line in Coconut source)
            method != b"POST"  #86 (line in Coconut source)
            or maybe(  #87 (line in Coconut source)
                True, _coconut_base_compose(mk, (_coconut_complex_partial((_coconut_in), {1: simpleContentTypes}, 2, ()), 0, False)), lookup(_CONTENT_TYPE, headers)))  #88 (line in Coconut source)
    else:  #85 (line in Coconut source)
        if not (method in simpleMethods):  #85 (line in Coconut source)
            return False  #85 (line in Coconut source)
        _coconut_tail_operand_0 = all((name in simpleHeaders for name, _value in headers))  #85 (line in Coconut source)
        if not _coconut_tail_operand_0:  #86 (line in Coconut source)
            return _coconut_tail_operand_0  #86 (line in Coconut source)
        _coconut_tail_operand_0 = method != b"POST"  #86 (line in Coconut source)
        if _coconut_tail_operand_0:  #87 (line in Coconut source)
            return _coconut_tail_operand_0  #87 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #87 (line in Coconut source)
                True, _coconut_base_compose(mk, (_coconut_complex_partial((_coconut_in), {1: simpleContentTypes}, 2, ()), 0, False)), lookup(_CONTENT_TYPE, headers))  #88 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSimple)  #81 (line in Coconut source)


_CONTENT_TYPE = mk(b"Content-Type")  #93 (line in Coconut source)


class CorsResourcePolicy(_coconut.NamedTuple("CorsResourcePolicy", [("corsOrigins", 'Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[Origin], bool])]'), ("corsMethods", '_coconut.typing.Sequence[bytes]'), ("corsRequestHeaders", '_coconut.typing.Sequence[T.Any]'), ("corsExposedHeaders", 'Maybe[_coconut.typing.Sequence[T.Any]]'), ("corsMaxAge", 'Maybe[int]'), ("corsVaryOrigin", 'bool'), ("corsRequireOrigin", 'bool'), ("corsIgnoreFailures", 'bool')])):  #96 (line in Coconut source)
    """
    data CorsResourcePolicy = CorsResourcePolicy {
        corsOrigins :: Maybe ([Origin], Bool), corsMethods :: [Method], corsRequestHeaders :: [HeaderName],
        corsExposedHeaders :: Maybe [HeaderName], corsMaxAge :: Maybe Int, corsVaryOrigin :: Bool,
        corsRequireOrigin :: Bool, corsIgnoreFailures :: Bool
    }
    -- which origins can use it (Nothing for all of them), and whether that's
    --  along with their visitors' cookies; what they can do and send; what
    --  they can see; and how many seconds they can remember this for
    """  #115 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('corsOrigins', 'corsMethods', 'corsRequestHeaders', 'corsExposedHeaders', 'corsMaxAge', 'corsVaryOrigin', 'corsRequireOrigin', 'corsIgnoreFailures')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        corsOrigins: Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[Origin], bool])]  #96 (line in Coconut source)
        corsMethods: _coconut.typing.Sequence[bytes]  #96 (line in Coconut source)
        corsRequestHeaders: _coconut.typing.Sequence[T.Any]  #96 (line in Coconut source)
        corsExposedHeaders: Maybe[_coconut.typing.Sequence[T.Any]]  #96 (line in Coconut source)
        corsMaxAge: Maybe[int]  #96 (line in Coconut source)
        corsVaryOrigin: bool  #96 (line in Coconut source)
        corsRequireOrigin: bool  #96 (line in Coconut source)
        corsIgnoreFailures: bool  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (corsOrigins, corsMethods, corsRequestHeaders, corsExposedHeaders, corsMaxAge, corsVaryOrigin, corsRequireOrigin, corsIgnoreFailures,) = _coconut.data_field_getters(8)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    def __new__(cls,  #96 (line in Coconut source)
        corsOrigins: Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[Origin], bool])]=nothing,  #97 (line in Coconut source)
        corsMethods: _coconut.typing.Sequence[bytes]=simpleMethods,  #98 (line in Coconut source)
        corsRequestHeaders: _coconut.typing.Sequence[T.Any]=[],  #99 (line in Coconut source)
        corsExposedHeaders: Maybe[_coconut.typing.Sequence[T.Any]]=nothing,  #100 (line in Coconut source)
        corsMaxAge: Maybe[int]=nothing,  #101 (line in Coconut source)
        corsVaryOrigin: bool=False,  #102 (line in Coconut source)
        corsRequireOrigin: bool=False,  #103 (line in Coconut source)
        corsIgnoreFailures: bool=False):  #104 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (corsOrigins, corsMethods, corsRequestHeaders, corsExposedHeaders, corsMaxAge, corsVaryOrigin, corsRequireOrigin, corsIgnoreFailures))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #96 (line in Coconut source)
        _field_defaults = {"corsOrigins": __new__.__defaults__[0], "corsMethods": __new__.__defaults__[1], "corsRequestHeaders": __new__.__defaults__[2], "corsExposedHeaders": __new__.__defaults__[3], "corsMaxAge": __new__.__defaults__[4], "corsVaryOrigin": __new__.__defaults__[5], "corsRequireOrigin": __new__.__defaults__[6], "corsIgnoreFailures": __new__.__defaults__[7]}  #96 (line in Coconut source)
    __record_syntax__ = True  #116 (line in Coconut source)


    #: simpleCorsResourcePolicy :: CorsResourcePolicy
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('corsOrigins', 'corsMethods', 'corsRequestHeaders', 'corsExposedHeaders', 'corsMaxAge', 'corsVaryOrigin', 'corsRequireOrigin', 'corsIgnoreFailures'))  #116 (line in Coconut source)

simpleCorsResourcePolicy: CorsResourcePolicy = CorsResourcePolicy()  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _failure(message: bytes) -> Response:  #123 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(  #123 (line in Coconut source)
        status400, [("Content-Type", "text/html; charset=utf-8"),], message)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #123 (line in Coconut source)


def cors(policy_for: _coconut.typing.Callable[[Request], Maybe[CorsResourcePolicy]]) -> Middleware:  #128 (line in Coconut source)
    """
    cors :: (Request -> Maybe CorsResourcePolicy) -> Middleware
    """  #131 (line in Coconut source)
    return lambda app: lambda req, respond: _with_policy(  #132 (line in Coconut source)
        policy_for(req) if not _is_websocket(req) else nothing, app, req, respond)  #133 (line in Coconut source)


#: simpleCors :: Middleware
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cors)  #128 (line in Coconut source)


simpleCors: Middleware = cors(const(Just(simpleCorsResourcePolicy)))  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _is_websocket(req: Request) -> bool:  #141 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #141 (line in Coconut source)
        False, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), ((_coconut_complex_partial(_coconut.operator.eq, {1: b"websocket"}, 2, ())), 0, False)), lookup(mk(b"Upgrade"), req.requestHeaders))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_websocket)  #141 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    _Respond = _coconut.TypeAliasType("_Respond", '_coconut.typing.Callable[[Response], IO[ResponseReceived]]')  # type: _coconut.typing.TypeAlias  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #146 (line in Coconut source)



@_coconut_tco  #149 (line in Coconut source)
def _with_policy(  #149 (line in Coconut source)
    chosen: Maybe[CorsResourcePolicy],  #150 (line in Coconut source)
    app: Application,  #151 (line in Coconut source)
    req: Request,  #152 (line in Coconut source)
    respond: _Respond  #153 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #154 (line in Coconut source)
    _coconut_case_match_to_0 = (chosen, lookup(mk(b"Origin"), req.requestHeaders))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #156 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #156 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #156 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #156 (line in Coconut source)
            _coconut_match_set_name_policy = _coconut.unmatched  #156 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut.unmatched  #156 (line in Coconut source)
            policy = _coconut.unmatched  #156 (line in Coconut source)
            origin = _coconut.unmatched  #156 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #156 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #156 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_0[1]  #156 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #156 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_3 is not None):  #156 (line in Coconut source)
                    _coconut_match_set_name_policy = _coconut_match_temp_0[0]  #156 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_3[0]  #156 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_0:  #156 (line in Coconut source)
            policy = _coconut_match_set_name_policy  #156 (line in Coconut source)
            origin = _coconut_match_set_name_origin  #156 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #156 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(policy), Just(origin))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_apply)(policy, origin, app, req, respond)  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #157 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut.unmatched  #157 (line in Coconut source)
                policy = _coconut.unmatched  #157 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #157 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #157 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_4 or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #157 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_policy = _coconut_match_temp_5[0]  #157 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_case_match_check_0:  #157 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #157 (line in Coconut source)
            if _coconut_case_match_check_0 and not (policy.corsRequireOrigin):  #157 (line in Coconut source)
                _coconut_case_match_check_0 = False  #157 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #157 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(policy), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                assert policy.corsRequireOrigin  #157 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #157 (line in Coconut source)
                _failure(b"Origin header is missing"))  #158 (line in Coconut source)
    return _coconut_tail_call_of(app)(req, respond)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_policy)  #149 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _apply(  #163 (line in Coconut source)
    policy: CorsResourcePolicy,  #164 (line in Coconut source)
    origin: Origin,  #165 (line in Coconut source)
    app: Application,  #166 (line in Coconut source)
    req: Request,  #167 (line in Coconut source)
    respond: _Respond  #168 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #169 (line in Coconut source)
    allowed = _origin_headers(policy, origin)  #170 (line in Coconut source)
    extras = (  #171 (line in Coconut source)
        _preflight_headers(policy, req)  #172 (line in Coconut source)
        if req.requestMethod == b"OPTIONS"  #173 (line in Coconut source)
        else Right(_exposed(policy)))  #174 (line in Coconut source)
    _coconut_case_match_to_1 = (allowed, extras)  #176 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #177 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #177 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #177 (line in Coconut source)
            _coconut_match_set_name_common = _coconut.unmatched  #177 (line in Coconut source)
            _coconut_match_set_name_others = _coconut.unmatched  #177 (line in Coconut source)
            common = _coconut.unmatched  #177 (line in Coconut source)
            others = _coconut.unmatched  #177 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #177 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_1[0]  #177 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_1[1]  #177 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_7, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #177 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #177 (line in Coconut source)
                    _coconut_match_set_name_common = _coconut_match_temp_8[0]  #177 (line in Coconut source)
                    _coconut_match_set_name_others = _coconut_match_temp_9[0]  #177 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #177 (line in Coconut source)
        if _coconut_case_match_check_1:  #177 (line in Coconut source)
            common = _coconut_match_set_name_common  #177 (line in Coconut source)
            others = _coconut_match_set_name_others  #177 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #177 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(common), Right(others))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #177 (line in Coconut source)
        headers = [*common, *others]  #178 (line in Coconut source)
        if req.requestMethod == b"OPTIONS":  #179 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, headers, b""))  #180 (line in Coconut source)
        return _coconut_tail_call_of(app)(req, _coconut_base_compose(_coconut_lambda_partial(mapResponseHeaders, lambda own: [*own, *headers]), (respond, 0, False)))  #181 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #182 (line in Coconut source)
        _coconut_case_match_check_1 = True  #182 (line in Coconut source)
        if _coconut_case_match_check_1 and not (policy.corsIgnoreFailures):  #182 (line in Coconut source)
            _coconut_case_match_check_1 = False  #182 (line in Coconut source)
            if not TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #182 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                assert policy.corsIgnoreFailures  #182 (line in Coconut source)
            return _coconut_tail_call_of(app)(req, respond)  #183 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #184 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #184 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #184 (line in Coconut source)
                _coconut_match_set_name_message = _coconut.unmatched  #184 (line in Coconut source)
                message = _coconut.unmatched  #184 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #184 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_case_match_to_1[0]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #184 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_11[0]  #184 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_case_match_check_1:  #184 (line in Coconut source)
                message = _coconut_match_set_name_message  #184 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #184 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(message), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #184 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #184 (line in Coconut source)
            return _coconut_tail_call_of(respond)(_failure(message))  #185 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #186 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #186 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], _coconut.unhandled_data_type(Left, 1)[0] or Left)  #186 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1])  #186 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #186 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut.unmatched  #186 (line in Coconut source)
                problem = _coconut.unmatched  #186 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #186 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_case_match_to_1[1]  #186 (line in Coconut source)
                _coconut_case_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_case_match_check_1:  #186 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #186 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #186 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, problem)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #186 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #186 (line in Coconut source)
            return _coconut_tail_call_of(respond)(_failure(either(ident, const(b""), problem)))  #187 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #176 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 2:  #176 (line in Coconut source)
                _coconut.match_already_handled()  #176 (line in Coconut source)
            else:  #176 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #176 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #176 (line in Coconut source)
            assert False  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply)  #163 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _origin_headers(  #190 (line in Coconut source)
    policy: CorsResourcePolicy,  #191 (line in Coconut source)
    origin: Origin  #192 (line in Coconut source)
    ) -> Either[bytes, _coconut.typing.Sequence[Header]]:  #193 (line in Coconut source)
    _coconut_case_match_to_2 = policy.corsOrigins  #194 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #195 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #195 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #195 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #195 (line in Coconut source)
            _coconut_case_match_check_2 = True  #195 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #195 (line in Coconut source)
        return _coconut_tail_call_of(Right)([(mk(b"Access-Control-Allow-Origin"), b"*"),])  #195 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #196 (line in Coconut source)
            _coconut_match_set_name_origins = _coconut.unmatched  #196 (line in Coconut source)
            _coconut_match_set_name_with_credentials = _coconut.unmatched  #196 (line in Coconut source)
            origins = _coconut.unmatched  #196 (line in Coconut source)
            with_credentials = _coconut.unmatched  #196 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #196 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #196 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_temp_13[0]  #196 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2):  #196 (line in Coconut source)
                    _coconut_match_set_name_origins = _coconut_match_temp_14[0]  #196 (line in Coconut source)
                    _coconut_match_set_name_with_credentials = _coconut_match_temp_14[1]  #196 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_2:  #196 (line in Coconut source)
            origins = _coconut_match_set_name_origins  #196 (line in Coconut source)
            with_credentials = _coconut_match_set_name_with_credentials  #196 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin in origins):  #196 (line in Coconut source)
            _coconut_case_match_check_2 = False  #196 (line in Coconut source)

        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #196 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((origins, with_credentials))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                assert origin in origins  #196 (line in Coconut source)
            return _coconut_tail_call_of(Right)([  #196 (line in Coconut source)
                (mk(b"Access-Control-Allow-Origin"), origin), *(  #197 (line in Coconut source)
                    [(mk(b"Access-Control-Allow-Credentials"), b"true"),]  #199 (line in Coconut source)
                    if with_credentials  #200 (line in Coconut source)
                    else []),  #201 (line in Coconut source)
                *([(mk(b"Vary"), b"Origin"),] if policy.corsVaryOrigin else [])])  #203 (line in Coconut source)
    return _coconut_tail_call_of(Left)(b"Unsupported origin: " + origin)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin_headers)  #190 (line in Coconut source)


def _names(names: _coconut.typing.Sequence[HeaderName]) -> bytes:  #208 (line in Coconut source)
    return b", ".join((name.original for name in names))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _exposed(policy: CorsResourcePolicy) -> _coconut.typing.Sequence[Header]:  #211 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([],  #212 (line in Coconut source)
        lambda names: [(  #214 (line in Coconut source)
                mk(b"Access-Control-Expose-Headers"),  #216 (line in Coconut source)
                _names(list(map(_header_name, names)))),],  #217 (line in Coconut source)
        policy.corsExposedHeaders)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exposed)  #211 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _preflight_headers(  #224 (line in Coconut source)
    policy: CorsResourcePolicy,  #225 (line in Coconut source)
    req: Request  #226 (line in Coconut source)
    ) -> Either[bytes, _coconut.typing.Sequence[Header]]:  #227 (line in Coconut source)
    methods = list(dict.fromkeys([*policy.corsMethods, *simpleMethods]))  #228 (line in Coconut source)
    headers = list(dict.fromkeys([  #229 (line in Coconut source)
        *map(_header_name, policy.corsRequestHeaders),  #230 (line in Coconut source)
        *(name for name in simpleHeaders if name != _CONTENT_TYPE)]))  #231 (line in Coconut source)
    wanted_method = maybe(  #233 (line in Coconut source)
        None, ident, lookup(mk(b"Access-Control-Request-Method"), req.requestHeaders))  #234 (line in Coconut source)
    asked = maybe(  #236 (line in Coconut source)
        None, ident, lookup(mk(b"Access-Control-Request-Headers"), req.requestHeaders))  #237 (line in Coconut source)
    wanted_headers = [  #239 (line in Coconut source)
        mk(name.strip()) for name in ((b"" if asked is None else asked)).split(b",") if name.strip()]  #240 (line in Coconut source)
    if wanted_method is None:  #242 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #243 (line in Coconut source)
            b"Access-Control-Request-Method header is missing in CORS preflight request")  #244 (line in Coconut source)
    if wanted_method not in methods:  #246 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #247 (line in Coconut source)
            b"Method requested in Access-Control-Request-Method of CORS request is not supported; requested: "  #248 (line in Coconut source)
            + wanted_method + b"; supported are " + b", ".join(methods) + b".")  #249 (line in Coconut source)
    if not all((name in headers for name in wanted_headers)):  #251 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #252 (line in Coconut source)
            b"HTTP header requested in Access-Control-Request-Headers of CORS request is not supported; requested: "  #253 (line in Coconut source)
            + _names(wanted_headers) + b"; supported are " + _names(headers) + b".")  #254 (line in Coconut source)
    return _coconut_tail_call_of(Right)([  #256 (line in Coconut source)
        (mk(b"Access-Control-Allow-Methods"), b", ".join(methods)), *(  #257 (line in Coconut source)
            [(mk(b"Access-Control-Allow-Headers"), _names(headers)),]  #259 (line in Coconut source)
            if asked is not None  #260 (line in Coconut source)
            else []),  #261 (line in Coconut source)
        *maybe([],  #263 (line in Coconut source)
            lambda seconds: [(mk(b"Access-Control-Max-Age"), b"%d" % seconds),],  #265 (line in Coconut source)
            policy.corsMaxAge)])  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preflight_headers)  #224 (line in Coconut source)


__all__ = [  #271 (line in Coconut source)
    "simpleHeaders",  #272 (line in Coconut source)
    "simpleMethods",  #273 (line in Coconut source)
    "isSimple",  #274 (line in Coconut source)
    "CorsResourcePolicy",  #275 (line in Coconut source)
    "simpleCorsResourcePolicy",  #276 (line in Coconut source)
    "cors",  #277 (line in Coconut source)
    "simpleCors",  #278 (line in Coconut source)
    "Origin"]  #279 (line in Coconut source)
