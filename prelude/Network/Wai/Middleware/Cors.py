#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x693d977e

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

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
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)
from prelude.Data.List import lookup  #19 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #21 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status400  #21 (line in Coconut source)
from prelude.Network.Wai import Application  #22 (line in Coconut source)
from prelude.Network.Wai import Middleware  #22 (line in Coconut source)
from prelude.Network.Wai import Request  #22 (line in Coconut source)
from prelude.Network.Wai import Response  #22 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #22 (line in Coconut source)
from prelude.Network.Wai import mapResponseHeaders  #22 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #22 (line in Coconut source)


#: type Origin = ByteString
#: -- such as b"https://example.com"
if TYPE_CHECKING:  #35 (line in Coconut source)
    Origin = _coconut.TypeAliasType("Origin", 'bytes')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Origin = _coconut_type_alias('Origin', 'bytes', _coconut.globals())  #35 (line in Coconut source)


#: simpleHeaders :: [HeaderName]
#: -- what can be sent without being allowed to (though Content-Type can only
#: --  be one of simpleContentTypes)
simpleHeaders: _coconut.typing.Sequence[HeaderName] = (  #40 (line in Coconut source)
    (list)(  #43 (line in Coconut source)
    (map)(mk, [b"Accept", b"Accept-Language", b"Content-Language", b"Content-Type"])))  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: simpleResponseHeaders :: [HeaderName]
simpleResponseHeaders: _coconut.typing.Sequence[HeaderName] = (  #47 (line in Coconut source)
    (list)(  #50 (line in Coconut source)
    (map)(mk, [b"Cache-Control", b"Content-Language", b"Content-Type", b"Expires", b"Last-Modified", b"Pragma"])))  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

#: simpleContentTypes :: [CI ByteString]
simpleContentTypes: _coconut.typing.Sequence[HeaderName] = (  #54 (line in Coconut source)
    (list)((map)(mk, [b"application/x-www-form-urlencoded", b"multipart/form-data", b"text/plain"])))  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)

#: simpleMethods :: [Method]
simpleMethods: _coconut.typing.Sequence[bytes] = [b"GET", b"HEAD", b"POST"]  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def isSimple(method: bytes, headers: _coconut.typing.Sequence[Header]) -> bool:  #62 (line in Coconut source)
    """
    isSimple :: Method -> RequestHeaders -> Bool
    """  #65 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        return method in simpleMethods and all((name in simpleHeaders for name, _value in headers)) and (  #66 (line in Coconut source)
            method != b"POST" or maybe(True, _coconut_base_compose(mk, (_coconut_complex_partial((_coconut_in), {1: simpleContentTypes}, 2, ()), 0, False)), lookup(_CONTENT_TYPE, headers)))  #67 (line in Coconut source)
    else:  #66 (line in Coconut source)
        if not (method in simpleMethods):  #66 (line in Coconut source)
            return False  #66 (line in Coconut source)
        _coconut_tail_operand_0 = all((name in simpleHeaders for name, _value in headers))  #66 (line in Coconut source)
        if not _coconut_tail_operand_0:  #67 (line in Coconut source)
            return _coconut_tail_operand_0  #67 (line in Coconut source)
        _coconut_tail_operand_0 = method != b"POST"  #67 (line in Coconut source)
        if _coconut_tail_operand_0:  #67 (line in Coconut source)
            return _coconut_tail_operand_0  #67 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(True, _coconut_base_compose(mk, (_coconut_complex_partial((_coconut_in), {1: simpleContentTypes}, 2, ()), 0, False)), lookup(_CONTENT_TYPE, headers))  #67 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSimple)  #62 (line in Coconut source)


_CONTENT_TYPE = mk(b"Content-Type")  #71 (line in Coconut source)


class CorsResourcePolicy(_coconut.typing.NamedTuple("CorsResourcePolicy", [("corsOrigins", 'Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[Origin], bool])]'), ("corsMethods", '_coconut.typing.Sequence[bytes]'), ("corsRequestHeaders", '_coconut.typing.Sequence[T.Any]'), ("corsExposedHeaders", 'Maybe[_coconut.typing.Sequence[T.Any]]'), ("corsMaxAge", 'Maybe[int]'), ("corsVaryOrigin", 'bool'), ("corsRequireOrigin", 'bool'), ("corsIgnoreFailures", 'bool')])):  #74 (line in Coconut source)
    """
    data CorsResourcePolicy = CorsResourcePolicy {
        corsOrigins :: Maybe ([Origin], Bool), corsMethods :: [Method], corsRequestHeaders :: [HeaderName],
        corsExposedHeaders :: Maybe [HeaderName], corsMaxAge :: Maybe Int, corsVaryOrigin :: Bool,
        corsRequireOrigin :: Bool, corsIgnoreFailures :: Bool
    }
    -- which origins can use it (Nothing for all of them), and whether that's
    --  along with their visitors' cookies; what they can do and send; what
    --  they can see; and how many seconds they can remember this for
    """  #93 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('corsOrigins', 'corsMethods', 'corsRequestHeaders', 'corsExposedHeaders', 'corsMaxAge', 'corsVaryOrigin', 'corsRequireOrigin', 'corsIgnoreFailures')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        corsOrigins: Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[Origin], bool])]  #74 (line in Coconut source)
        corsMethods: _coconut.typing.Sequence[bytes]  #74 (line in Coconut source)
        corsRequestHeaders: _coconut.typing.Sequence[T.Any]  #74 (line in Coconut source)
        corsExposedHeaders: Maybe[_coconut.typing.Sequence[T.Any]]  #74 (line in Coconut source)
        corsMaxAge: Maybe[int]  #74 (line in Coconut source)
        corsVaryOrigin: bool  #74 (line in Coconut source)
        corsRequireOrigin: bool  #74 (line in Coconut source)
        corsIgnoreFailures: bool  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (corsOrigins, corsMethods, corsRequestHeaders, corsExposedHeaders, corsMaxAge, corsVaryOrigin, corsRequireOrigin, corsIgnoreFailures,) = _coconut.data_field_getters(8)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    def __new__(cls,  #74 (line in Coconut source)
        corsOrigins: Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[Origin], bool])]=nothing,  #75 (line in Coconut source)
        corsMethods: _coconut.typing.Sequence[bytes]=simpleMethods,  #76 (line in Coconut source)
        corsRequestHeaders: _coconut.typing.Sequence[T.Any]=[],  #77 (line in Coconut source)
        corsExposedHeaders: Maybe[_coconut.typing.Sequence[T.Any]]=nothing,  #78 (line in Coconut source)
        corsMaxAge: Maybe[int]=nothing,  #79 (line in Coconut source)
        corsVaryOrigin: bool=False,  #80 (line in Coconut source)
        corsRequireOrigin: bool=False,  #81 (line in Coconut source)
        corsIgnoreFailures: bool=False):  #82 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (corsOrigins, corsMethods, corsRequestHeaders, corsExposedHeaders, corsMaxAge, corsVaryOrigin, corsRequireOrigin, corsIgnoreFailures))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #74 (line in Coconut source)
        _field_defaults = {"corsOrigins": __new__.__defaults__[0], "corsMethods": __new__.__defaults__[1], "corsRequestHeaders": __new__.__defaults__[2], "corsExposedHeaders": __new__.__defaults__[3], "corsMaxAge": __new__.__defaults__[4], "corsVaryOrigin": __new__.__defaults__[5], "corsRequireOrigin": __new__.__defaults__[6], "corsIgnoreFailures": __new__.__defaults__[7]}  #74 (line in Coconut source)
    __record_syntax__ = True  #94 (line in Coconut source)


#: simpleCorsResourcePolicy :: CorsResourcePolicy
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('corsOrigins', 'corsMethods', 'corsRequestHeaders', 'corsExposedHeaders', 'corsMaxAge', 'corsVaryOrigin', 'corsRequireOrigin', 'corsIgnoreFailures'))  #94 (line in Coconut source)

simpleCorsResourcePolicy: CorsResourcePolicy = CorsResourcePolicy()  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _failure(message: bytes) -> Response:  #101 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(  #101 (line in Coconut source)
        status400, [("Content-Type", "text/html; charset=utf-8"),], message)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #101 (line in Coconut source)


def cors(policy_for: _coconut.typing.Callable[[Request], Maybe[CorsResourcePolicy]]) -> Middleware:  #106 (line in Coconut source)
    """
    cors :: (Request -> Maybe CorsResourcePolicy) -> Middleware
    """  #109 (line in Coconut source)
    return lambda app: lambda req, respond: _with_policy(policy_for(req) if not _is_websocket(req) else nothing, app, req, respond)  #110 (line in Coconut source)


#: simpleCors :: Middleware
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cors)  #106 (line in Coconut source)


simpleCors: Middleware = cors(const(Just(simpleCorsResourcePolicy)))  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _is_websocket(req: Request) -> bool:  #117 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #117 (line in Coconut source)
        False, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), ((_coconut_complex_partial(_coconut.operator.eq, {1: b"websocket"}, 2, ())), 0, False)), lookup(mk(b"Upgrade"), req.requestHeaders))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_websocket)  #117 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    _Respond = _coconut.TypeAliasType("_Respond", '_coconut.typing.Callable[[Response], IO[ResponseReceived]]')  # type: _coconut.typing.TypeAlias  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #122 (line in Coconut source)



@_coconut_tco  #125 (line in Coconut source)
def _with_policy(  #125 (line in Coconut source)
    chosen: Maybe[CorsResourcePolicy], app: Application, req: Request, respond: _Respond  #126 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #127 (line in Coconut source)
    _coconut_case_match_to_0 = (chosen, lookup(mk(b"Origin"), req.requestHeaders))  #128 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #129 (line in Coconut source)
        _coconut_match_set_name_policy = _coconut_sentinel  #129 (line in Coconut source)
        _coconut_match_set_name_origin = _coconut_sentinel  #129 (line in Coconut source)
        policy = _coconut_sentinel  #129 (line in Coconut source)
        origin = _coconut_sentinel  #129 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #129 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #129 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #129 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.isinstance(_coconut_match_temp_1, Just)):  #129 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #129 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_temp_2[0]  #129 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_3[0]  #129 (line in Coconut source)
                _coconut_case_match_check_0 = True  #129 (line in Coconut source)
    if _coconut_case_match_check_0:  #129 (line in Coconut source)
        policy = _coconut_match_set_name_policy  #129 (line in Coconut source)
        origin = _coconut_match_set_name_origin  #129 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #129 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(policy), Just(origin)) = _apply(policy, origin, app, req, respond)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
        return _coconut_tail_call_of(_apply)(policy, origin, app, req, respond)  #129 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
            _coconut_match_set_name_policy = _coconut_sentinel  #130 (line in Coconut source)
            policy = _coconut_sentinel  #130 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #130 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_4, Just):  #130 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #130 (line in Coconut source)
                    _coconut_match_set_name_policy = _coconut_match_temp_5[0]  #130 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
        if _coconut_case_match_check_0:  #130 (line in Coconut source)
            policy = _coconut_match_set_name_policy  #130 (line in Coconut source)
        if _coconut_case_match_check_0 and not (policy.corsRequireOrigin):  #130 (line in Coconut source)
            _coconut_case_match_check_0 = False  #130 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #130 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(policy), _) if policy.corsRequireOrigin = respond(_failure(b"Origin header is missing"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                assert policy.corsRequireOrigin  #130 (line in Coconut source)
            return _coconut_tail_call_of(respond)(_failure(b"Origin header is missing"))  #130 (line in Coconut source)
    return _coconut_tail_call_of(app)(req, respond)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_policy)  #125 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _apply(  #134 (line in Coconut source)
    policy: CorsResourcePolicy, origin: Origin, app: Application, req: Request, respond: _Respond  #135 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #136 (line in Coconut source)
    allowed = _origin_headers(policy, origin)  #137 (line in Coconut source)
    extras = _preflight_headers(policy, req) if req.requestMethod == b"OPTIONS" else Right(_exposed(policy))  #138 (line in Coconut source)
    _coconut_case_match_to_1 = (allowed, extras)  #139 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #140 (line in Coconut source)
        _coconut_match_set_name_common = _coconut_sentinel  #140 (line in Coconut source)
        _coconut_match_set_name_others = _coconut_sentinel  #140 (line in Coconut source)
        common = _coconut_sentinel  #140 (line in Coconut source)
        others = _coconut_sentinel  #140 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #140 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_1[0]  #140 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_case_match_to_1[1]  #140 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_6, Right)) and (_coconut.isinstance(_coconut_match_temp_7, Right)):  #140 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
            if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #140 (line in Coconut source)
                _coconut_match_set_name_common = _coconut_match_temp_8[0]  #140 (line in Coconut source)
                _coconut_match_set_name_others = _coconut_match_temp_9[0]  #140 (line in Coconut source)
                _coconut_case_match_check_1 = True  #140 (line in Coconut source)
    if _coconut_case_match_check_1:  #140 (line in Coconut source)
        common = _coconut_match_set_name_common  #140 (line in Coconut source)
        others = _coconut_match_set_name_others  #140 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #140 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(common), Right(others)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #140 (line in Coconut source)
        headers = [*common, *others]  #141 (line in Coconut source)
        if req.requestMethod == b"OPTIONS":  #142 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, headers, b""))  #143 (line in Coconut source)
        return _coconut_tail_call_of(app)(req, _coconut_base_compose(_coconut_lambda_partial(mapResponseHeaders, lambda own: [*own, *headers]), (respond, 0, False)))  #144 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #145 (line in Coconut source)
        _coconut_case_match_check_1 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_1 and not (policy.corsIgnoreFailures):  #145 (line in Coconut source)
            _coconut_case_match_check_1 = False  #145 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                assert policy.corsIgnoreFailures  #145 (line in Coconut source)
            return _coconut_tail_call_of(app)(req, respond)  #146 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #147 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_sentinel  #147 (line in Coconut source)
            message = _coconut_sentinel  #147 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #147 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1[0]  #147 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_10, Left):  #147 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #147 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_11[0]  #147 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_1:  #147 (line in Coconut source)
            message = _coconut_match_set_name_message  #147 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #147 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(message), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #147 (line in Coconut source)
            return _coconut_tail_call_of(respond)(_failure(message))  #148 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #149 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_sentinel  #149 (line in Coconut source)
            problem = _coconut_sentinel  #149 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #149 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_case_match_to_1[1]  #149 (line in Coconut source)
            _coconut_case_match_check_1 = True  #149 (line in Coconut source)
        if _coconut_case_match_check_1:  #149 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #149 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #149 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, problem):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #149 (line in Coconut source)
            return _coconut_tail_call_of(respond)(_failure(either(ident, const(b""), problem)))  #150 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #139 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 2:  #139 (line in Coconut source)
                _coconut.match_already_handled()  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #139 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply)  #134 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _origin_headers(policy: CorsResourcePolicy, origin: Origin) -> Either[bytes, _coconut.typing.Sequence[Header]]:  #153 (line in Coconut source)
    _coconut_case_match_to_2 = policy.corsOrigins  #154 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #155 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #155 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #155 (line in Coconut source)
            _coconut_case_match_check_2 = True  #155 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #155 (line in Coconut source)
        return _coconut_tail_call_of(Right)([(mk(b"Access-Control-Allow-Origin"), b"*"),])  #155 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #156 (line in Coconut source)
            _coconut_match_set_name_origins = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_match_set_name_with_credentials = _coconut_sentinel  #156 (line in Coconut source)
            origins = _coconut_sentinel  #156 (line in Coconut source)
            with_credentials = _coconut_sentinel  #156 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #156 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #156 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_temp_13[0]  #156 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #156 (line in Coconut source)
                    _coconut_match_set_name_origins = _coconut_match_temp_14[0]  #156 (line in Coconut source)
                    _coconut_match_set_name_with_credentials = _coconut_match_temp_14[1]  #156 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_2:  #156 (line in Coconut source)
            origins = _coconut_match_set_name_origins  #156 (line in Coconut source)
            with_credentials = _coconut_match_set_name_with_credentials  #156 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin in origins):  #156 (line in Coconut source)
            _coconut_case_match_check_2 = False  #156 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #156 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((origins, with_credentials)) if origin in origins = Right([\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                assert origin in origins  #156 (line in Coconut source)
            return _coconut_tail_call_of(Right)([  #156 (line in Coconut source)
                (mk(b"Access-Control-Allow-Origin"), origin),  #157 (line in Coconut source)
                *([(mk(b"Access-Control-Allow-Credentials"), b"true"),] if with_credentials else []),  #158 (line in Coconut source)
                *([(mk(b"Vary"), b"Origin"),] if policy.corsVaryOrigin else [])])  #159 (line in Coconut source)
    return _coconut_tail_call_of(Left)(b"Unsupported origin: " + origin)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin_headers)  #153 (line in Coconut source)


def _names(names: _coconut.typing.Sequence[HeaderName]) -> bytes:  #164 (line in Coconut source)
    return b", ".join((name.original for name in names))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _exposed(policy: CorsResourcePolicy) -> _coconut.typing.Sequence[Header]:  #167 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([],  #168 (line in Coconut source)
        lambda names: [(mk(b"Access-Control-Expose-Headers"), _names(list(map(_header_name, names)))),],  #170 (line in Coconut source)
        policy.corsExposedHeaders)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exposed)  #167 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _preflight_headers(policy: CorsResourcePolicy, req: Request) -> Either[bytes, _coconut.typing.Sequence[Header]]:  #175 (line in Coconut source)
    methods = list(dict.fromkeys([*policy.corsMethods, *simpleMethods]))  #176 (line in Coconut source)
    headers = list(dict.fromkeys([  #177 (line in Coconut source)
        *map(_header_name, policy.corsRequestHeaders), *(name for name in simpleHeaders if name != _CONTENT_TYPE)]))  #178 (line in Coconut source)
    wanted_method = maybe(None, ident, lookup(mk(b"Access-Control-Request-Method"), req.requestHeaders))  #180 (line in Coconut source)
    asked = maybe(None, ident, lookup(mk(b"Access-Control-Request-Headers"), req.requestHeaders))  #181 (line in Coconut source)
    wanted_headers = [mk(name.strip()) for name in ((b"" if asked is None else asked)).split(b",") if name.strip()]  #182 (line in Coconut source)
    if wanted_method is None:  #183 (line in Coconut source)
        return _coconut_tail_call_of(Left)(b"Access-Control-Request-Method header is missing in CORS preflight request")  #184 (line in Coconut source)
    if wanted_method not in methods:  #185 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #186 (line in Coconut source)
            b"Method requested in Access-Control-Request-Method of CORS request is not supported; requested: "  #187 (line in Coconut source)
            + wanted_method + b"; supported are " + b", ".join(methods) + b".")  #188 (line in Coconut source)
    if not all((name in headers for name in wanted_headers)):  #190 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #191 (line in Coconut source)
            b"HTTP header requested in Access-Control-Request-Headers of CORS request is not supported; requested: "  #192 (line in Coconut source)
            + _names(wanted_headers) + b"; supported are " + _names(headers) + b".")  #193 (line in Coconut source)
    return _coconut_tail_call_of(Right)([  #195 (line in Coconut source)
        (mk(b"Access-Control-Allow-Methods"), b", ".join(methods)),  #196 (line in Coconut source)
        *([(mk(b"Access-Control-Allow-Headers"), _names(headers)),] if asked is not None else []),  #197 (line in Coconut source)
        *maybe([], lambda seconds: [(mk(b"Access-Control-Max-Age"), b"%d" % seconds),], policy.corsMaxAge)])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preflight_headers)  #175 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "simpleHeaders",  #203 (line in Coconut source)
    "simpleMethods",  #204 (line in Coconut source)
    "isSimple",  #205 (line in Coconut source)
    "CorsResourcePolicy",  #206 (line in Coconut source)
    "simpleCorsResourcePolicy",  #207 (line in Coconut source)
    "cors",  #208 (line in Coconut source)
    "simpleCors",  #209 (line in Coconut source)
    "Origin"]  #210 (line in Coconut source)
