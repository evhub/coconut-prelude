#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1338da81

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Servant/API/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API.Internal: what an API is made of. It's all exported by Servant.API.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import types as _types  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #9 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import DELETE  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import GET  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import PATCH  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import POST  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import PUT  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import StdMethod  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion as _HttpVersion  #12 (line in Coconut source)
from prelude.Network.Wai import Application  #13 (line in Coconut source)
from prelude.Network.Wai import SockAddr  #13 (line in Coconut source)
from prelude.Servant.API.ContentTypes import Accept  #14 (line in Coconut source)
from prelude.Servant.API.ContentTypes import ContentTypes  #14 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  #14 (line in Coconut source)
from prelude.Servant.API.Modifiers import Lenient  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifier  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifiers  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Optional  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Required  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Strict  #15 (line in Coconut source)
from prelude.Servant.Internal import ClientM  #23 (line in Coconut source)
from prelude.Servant.Internal import Handler  #23 (line in Coconut source)
from prelude.Servant.Internal import Response  #23 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)
import prelude.Data.Vault.Lazy as _Vault  #25 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    _None = _coconut.TypeAliasType("_None", '(_coconut.typing.Tuple[()])')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _None = _coconut_type_alias('_None', '(_coconut.typing.Tuple[()])', _coconut.globals())  #27 (line in Coconut source)


# APIs:


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_Ss_0 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_0")  #49 (line in Coconut source)
_coconut_typevar_Cs_0 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_0")  #49 (line in Coconut source)
_coconut_typevar_S2_0 = _coconut.typing.TypeVar("_coconut_typevar_S2_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_C2_0 = _coconut.typing.TypeVar("_coconut_typevar_C2_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_S2_1 = _coconut.typing.TypeVar("_coconut_typevar_S2_1", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_C2_1 = _coconut.typing.TypeVar("_coconut_typevar_C2_1", infer_variance=True)  #55 (line in Coconut source)
class Api(_coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_C_0]):  #32 (line in Coconut source)
    """
    An API, whose server is an S, and whose client is a C: Haskell's ServerT api
    Handler and Client ClientM api.

    A route's are functions of its arguments, in the order they're written, to
    a Handler and to a ClientM. For several APIs, they're tuples.
    """  #39 (line in Coconut source)

    def _served_by(self, _: _coconut_typevar_S_0, /) -> None:  #41 (line in Coconut source)
        """(For type checkers: whatever is a server for this has to be an S.)"""  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __rtruediv__(self, path: str) -> Api[_coconut_typevar_S_0, _coconut_typevar_C_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(  #44 (line in Coconut source)
            T.Any, Under(_parts(path), self))  #45 (line in Coconut source)


    @T.overload  #48 (line in Coconut source)
    def __or__(  #49 (line in Coconut source)
        self: Several[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_0]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_0]]],  #50 (line in Coconut source)
        other: Api[_coconut_typevar_S2_0, _coconut_typevar_C2_0]  #51 (line in Coconut source)
        ) -> Several[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_0], _coconut_typevar_S2_0], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_0], _coconut_typevar_C2_0]]:  #52 (line in Coconut source)
        ...  #49 (line in Coconut source)


    @T.overload  #54 (line in Coconut source)
    def __or__(self, other: Api[_coconut_typevar_S2_1, _coconut_typevar_C2_1]) -> Several[(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_S2_1]), (_coconut.typing.Tuple[_coconut_typevar_C_0, _coconut_typevar_C2_1])]:  #55 (line in Coconut source)
        ...  #55 (line in Coconut source)


    def __or__(self, other: T.Any) -> T.Any:  #57 (line in Coconut source)
        return Several((*self.apis, other) if (isinstance)(self, Several) else (self, other))  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #61 (line in Coconut source)
class Endpoint(Api[T.Callable[[], Handler[_coconut_typevar_A_0]], T.Callable[[], ClientM[_coconut_typevar_A_0]]], _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
    """What comes at the end of a route, and says what it results in."""  #62 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields_Several(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #65 (line in Coconut source)
        __match_args__ = ('apis',)  #65 (line in Coconut source)
        def __new__(cls, apis: 'T.Tuple[T.Any, ...]') -> 'Several[_coconut.typing.Any, _coconut.typing.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def apis(self) -> 'T.Tuple[T.Any, ...]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields_Several(_coconut.typing.NamedTuple("Several", [("apis", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class Several(_coconut_data_fields_Several[_coconut_typevar_S_1, _coconut_typevar_C_1], Api[_coconut_typevar_S_1, _coconut_typevar_C_1], _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #65 (line in Coconut source)
    """
    data a :<|> b = a :<|> b
    -- one API or another, written as a | b (or a | b | c, whose server is a
    --  tuple of three)
    """  #70 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('apis',)  #65 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        apis: T.Tuple[T.Any, ...]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apis,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apis',))  #65 (line in Coconut source)

_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.Tuple['T.Tuple[T.Any, ...]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #73 (line in Coconut source)
        __match_args__ = ('path', 'api')  #73 (line in Coconut source)
        def __new__(cls, path: 'T.Tuple[T.Any, ...]', api: 'T.Any') -> 'Under[_coconut.typing.Any, _coconut.typing.Any]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def path(self) -> 'T.Tuple[T.Any, ...]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def api(self) -> 'T.Any':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.NamedTuple("Under", [("path", 'T.Tuple[T.Any, ...]'), ("api", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
class Under(_coconut_data_fields_Under[_coconut_typevar_S_2, _coconut_typevar_C_2], Api[_coconut_typevar_S_2, _coconut_typevar_C_2], _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #73 (line in Coconut source)
    """
    data path :> api
    -- an API with something before it, written as path / api
    """  #77 (line in Coconut source)


# What can come before an endpoint:


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('path', 'api')  #73 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        path: T.Tuple[T.Any, ...]  #73 (line in Coconut source)
        api: T.Any  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, api,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'api'))  #73 (line in Coconut source)

_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_Ss_1 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_1")  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)
_coconut_typevar_Cs_1 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_1")  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)
_coconut_typevar_S2_2 = _coconut.typing.TypeVar("_coconut_typevar_S2_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #105 (line in Coconut source)
_coconut_typevar_C2_2 = _coconut.typing.TypeVar("_coconut_typevar_C2_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #105 (line in Coconut source)
_coconut_typevar_Ss_2 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_2")  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)
_coconut_typevar_S2_3 = _coconut.typing.TypeVar("_coconut_typevar_S2_3", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)
_coconut_typevar_C2_3 = _coconut.typing.TypeVar("_coconut_typevar_C2_3", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)
_coconut_typevar_Cs_2 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_2")  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)
_coconut_typevar_S2_4 = _coconut.typing.TypeVar("_coconut_typevar_S2_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)
_coconut_typevar_C2_4 = _coconut.typing.TypeVar("_coconut_typevar_C2_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)
_coconut_typevar_Ss_3 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_3")  #120 (line in Coconut source)
_coconut_typevar_Cs_3 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_3")  #120 (line in Coconut source)
_coconut_typevar_S2_5 = _coconut.typing.TypeVar("_coconut_typevar_S2_5", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_C2_5 = _coconut.typing.TypeVar("_coconut_typevar_C2_5", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_Ss_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_4")  #129 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_Ss_5 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_5")  #135 (line in Coconut source)
_coconut_typevar_Cs_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_4")  #135 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #135 (line in Coconut source)
class Combinator(_coconut.typing.Generic[_coconut_typevar_S_3, _coconut_typevar_C_3]):  #83 (line in Coconut source)
    """
    A part of a route that isn't its end. S and C are tuples of the types of the
    arguments that a server and a client have for it (none, or one). A new one
    is a subclass that has these numbers, and the methods that Servant.Server,
    Servant.Client, and Servant.Links ask for.
    """  #89 (line in Coconut source)

    serverArgs: int = 1  #91 (line in Coconut source)
    clientArgs: int = 1  #92 (line in Coconut source)
    linkArgs: int = 0  #93 (line in Coconut source)

    def __rtruediv__(self, path: str) -> Combinator[_coconut_typevar_S_3, _coconut_typevar_C_3]:  #95 (line in Coconut source)
        return Steps(  #95 (line in Coconut source)
            (*_parts(path), *_parts(self)))  #96 (line in Coconut source)


    @T.overload  #99 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_1]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_1]]], other: Endpoint[_coconut_typevar_A_1]) -> Api[T.Callable[[*_coconut_typevar_Ss_1,], Handler[_coconut_typevar_A_1]], T.Callable[[*_coconut_typevar_Cs_1,], ClientM[_coconut_typevar_A_1]]]:  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)


    @T.overload  #104 (line in Coconut source)
    def __truediv__(self: Combinator[_None, _None], other: Api[_coconut_typevar_S2_2, _coconut_typevar_C2_2]) -> Api[_coconut_typevar_S2_2, _coconut_typevar_C2_2]:  # pyright: ignore[reportOverlappingOverload]  #105 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #105 (line in Coconut source)


    @T.overload  #109 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_2]], _None], other: Api[_coconut_typevar_S2_3, _coconut_typevar_C2_3]) -> Api[T.Callable[[*_coconut_typevar_Ss_2,], _coconut_typevar_S2_3], _coconut_typevar_C2_3]:  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)


    @T.overload  #114 (line in Coconut source)
    def __truediv__(self: Combinator[_None, T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_2]]], other: Api[_coconut_typevar_S2_4, _coconut_typevar_C2_4]) -> Api[_coconut_typevar_S2_4, T.Callable[[*_coconut_typevar_Cs_2,], _coconut_typevar_C2_4]]:  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)


    @T.overload  #119 (line in Coconut source)
    def __truediv__(  #120 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_3]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_3]]],  #121 (line in Coconut source)
        other: Api[_coconut_typevar_S2_5, _coconut_typevar_C2_5]  #122 (line in Coconut source)
        ) -> Api[T.Callable[[*_coconut_typevar_Ss_3,], _coconut_typevar_S2_5], T.Callable[[*_coconut_typevar_Cs_3,], _coconut_typevar_C2_5]]:  #123 (line in Coconut source)
        ...  #120 (line in Coconut source)


    @T.overload  #125 (line in Coconut source)
    def __truediv__(self, other: _coconut.typing.Union[str, Combinator[_None, _None]]) -> Combinator[_coconut_typevar_S_3, _coconut_typevar_C_3]:  #126 (line in Coconut source)
        ...  #126 (line in Coconut source)


    @T.overload  #128 (line in Coconut source)
    def __truediv__(  #129 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4]], _coconut_typevar_C_3],  #130 (line in Coconut source)
        other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_2,]), _None]  #131 (line in Coconut source)
        ) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4], _coconut_typevar_A_2], _coconut_typevar_C_3]:  #132 (line in Coconut source)
        ...  #129 (line in Coconut source)


    @T.overload  #134 (line in Coconut source)
    def __truediv__(  #135 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4]]],  #136 (line in Coconut source)
        other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_3,]), (_coconut.typing.Tuple[_coconut_typevar_B_0,])]  #137 (line in Coconut source)
        ) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5], _coconut_typevar_A_3], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4], _coconut_typevar_B_0]]:  #138 (line in Coconut source)
        ...  #135 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #140 (line in Coconut source)
        return (Under(_parts(self), other)  #142 (line in Coconut source)
            if (isinstance)(other, Api)  #143 (line in Coconut source)
            else Steps((*_parts(self), *_parts(other))))  #144 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #141 (line in Coconut source)

_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #148 (line in Coconut source)
if TYPE_CHECKING:  #148 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #148 (line in Coconut source)
        __match_args__ = ('parts',)  #148 (line in Coconut source)
        def __new__(cls, parts: 'T.Tuple[T.Any, ...]') -> 'Steps[_coconut.typing.Any, _coconut.typing.Any]':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #148 (line in Coconut source)
        @_coconut.property  #148 (line in Coconut source)
        def parts(self) -> 'T.Tuple[T.Any, ...]':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.NamedTuple("Steps", [("parts", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #148 (line in Coconut source)
        __slots__ = ()  #148 (line in Coconut source)
class Steps(_coconut_data_fields_Steps[_coconut_typevar_S_4, _coconut_typevar_C_4], Combinator[_coconut_typevar_S_4, _coconut_typevar_C_4], _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #148 (line in Coconut source)
    """Several parts of a route."""  #149 (line in Coconut source)


    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('parts',)  #148 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #148 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #148 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #148 (line in Coconut source)

if TYPE_CHECKING:  #152 (line in Coconut source)
    def _parts(path: T.Any) -> T.Tuple[T.Any, ...]:  #152 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #152 (line in Coconut source)

        if _coconut.isinstance(path, str):  #155 (line in Coconut source)
            _coconut_case_path_0 = path  #155 (line in Coconut source)
            return tuple((name for name in _coconut_case_path_0.split("/") if name))  #155 (line in Coconut source)
        if _coconut.isinstance(path, Steps):  #156 (line in Coconut source)
            parts = path.parts  #156 (line in Coconut source)
            return parts  #156 (line in Coconut source)
        return (path,)  #157 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_match_params('0 path', {"path": 'T.Any', "return": 'T.Tuple[T.Any, ...]'})  #152 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #152 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #155 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #155 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                path = _coconut_match_set_name_path  #155 (line in Coconut source)

                return tuple((name for name in path.split("/") if name))  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Steps):  #156 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_1, Steps, 'Steps', 1)  #156 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_2[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #156 (line in Coconut source)

                return parts  #156 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #157 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_3  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                path = _coconut_match_set_name_path  #157 (line in Coconut source)

                return (path,)  #157 (line in Coconut source)



        if _coconut_match_check_0 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)




_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #160 (line in Coconut source)
if TYPE_CHECKING:  #160 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #160 (line in Coconut source)
        __match_args__ = ('mods', 'captureName', 'captureType')  #160 (line in Coconut source)
        def __new__(cls,  #160 (line in Coconut source)
            mods: 'Modifiers',  #161 (line in Coconut source)
            captureName: 'str',  #162 (line in Coconut source)
            captureType: 'T.Any') -> 'CaptureOf[_coconut.typing.Any, _coconut.typing.Any]':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
        @_coconut.property  #160 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #160 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
        @_coconut.property  #160 (line in Coconut source)
        def captureName(self) -> 'str':  #160 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
        @_coconut.property  #160 (line in Coconut source)
        def captureType(self) -> 'T.Any':  #160 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.NamedTuple("CaptureOf", [("mods", 'Modifiers'), ("captureName", 'str'), ("captureType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #160 (line in Coconut source)
        __slots__ = ()  #160 (line in Coconut source)
class CaptureOf(_coconut_data_fields_CaptureOf[_coconut_typevar_S_5, _coconut_typevar_C_5],  #160 (line in Coconut source)
    Combinator[_coconut_typevar_S_5, _coconut_typevar_C_5], _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #164 (line in Coconut source)
    """
    data Capture' mods sym a
    -- what a Capture is
    """  #168 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('mods', 'captureName', 'captureType')  #160 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        mods: Modifiers  #160 (line in Coconut source)
        captureName: str  #160 (line in Coconut source)
        captureType: T.Any  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, captureName, captureType,) = _coconut.data_field_getters(3)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    linkArgs = 1  #169 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'captureName', 'captureType'))  #169 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #172 (line in Coconut source)

def Capture(name: str, tp: TypeForm[_coconut_typevar_A_4]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_4,]), (_coconut.typing.Tuple[_coconut_typevar_A_4,])]:  #172 (line in Coconut source)
    """
    type Capture = Capture' '[] :: Symbol -> Type -> Type
    -- part of the path, by way of Web.HttpApiData: "users" / Capture("id", int)
    """  #176 (line in Coconut source)
    return CaptureOf([], name, tp)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture)  #172 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #181 (line in Coconut source)

@T.overload  #180 (line in Coconut source)
def Capture_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Strict], T.Type[Required], Description])], name: str, tp: TypeForm[_coconut_typevar_A_5]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_5,]), (_coconut.typing.Tuple[_coconut_typevar_A_5,])]:  # pyright: ignore[reportOverlappingOverload]  #181 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #180 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #183 (line in Coconut source)

@T.overload  #182 (line in Coconut source)
def Capture_(  #183 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required], Description])],  #184 (line in Coconut source)
    name: str,  #185 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6]  #186 (line in Coconut source)
    ) -> CaptureOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_6],]), (_coconut.typing.Tuple[_coconut_typevar_A_6,])]:  #187 (line in Coconut source)
    ...  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #182 (line in Coconut source)


def Capture_(mods: Modifiers, name: str, tp: T.Any) -> T.Any:  #190 (line in Coconut source)
    """
    data Capture' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- Capture_([Lenient], "id", int) is an Either, for a handler that wants to
    --  know about the ones that can't be parsed (which no other route gets)
    """  #195 (line in Coconut source)
    return CaptureOf(mods, name, tp)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #190 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #199 (line in Coconut source)
if TYPE_CHECKING:  #199 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_7]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #199 (line in Coconut source)
        __match_args__ = ('captureName', 'captureType')  #199 (line in Coconut source)
        def __new__(cls,  #199 (line in Coconut source)
            captureName: 'str',  #200 (line in Coconut source)
            captureType: 'TypeForm[_coconut_typevar_A_7]'):  #201 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #199 (line in Coconut source)
        @_coconut.property  #199 (line in Coconut source)
        def captureName(self) -> 'str':  #199 (line in Coconut source)
            raise _coconut.NotImplementedError()  #199 (line in Coconut source)
        @_coconut.property  #199 (line in Coconut source)
        def captureType(self) -> 'TypeForm[_coconut_typevar_A_7]':  #199 (line in Coconut source)
            raise _coconut.NotImplementedError()  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.NamedTuple("CaptureAll", [("captureName", 'str'), ("captureType", 'TypeForm[_coconut_typevar_A_7]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #199 (line in Coconut source)
        __slots__ = ()  #199 (line in Coconut source)
class CaptureAll(_coconut_data_fields_CaptureAll[_coconut_typevar_A_7],  #199 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_7]], T.Tuple[T.Sequence[_coconut_typevar_A_7]]], _coconut.typing.Generic[_coconut_typevar_A_7]):  #202 (line in Coconut source)
    """
    data CaptureAll (sym :: Symbol) (a :: Type)
    -- all of the rest of the path
    """  #206 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('captureName', 'captureType')  #199 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        captureName: str  #199 (line in Coconut source)
        captureType: TypeForm[_coconut_typevar_A_7]  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captureName, captureType,) = _coconut.data_field_getters(2)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    linkArgs = 1  #207 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captureName', 'captureType'))  #207 (line in Coconut source)

_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #210 (line in Coconut source)
if TYPE_CHECKING:  #210 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #210 (line in Coconut source)
        __match_args__ = ('mods', 'paramName', 'paramType')  #210 (line in Coconut source)
        def __new__(cls,  #210 (line in Coconut source)
            mods: 'Modifiers',  #211 (line in Coconut source)
            paramName: 'str',  #212 (line in Coconut source)
            paramType: 'T.Any') -> 'QueryParamOf[_coconut.typing.Any, _coconut.typing.Any]':  #213 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def paramName(self) -> 'str':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def paramType(self) -> 'T.Any':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.NamedTuple("QueryParamOf", [("mods", 'Modifiers'), ("paramName", 'str'), ("paramType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #210 (line in Coconut source)
        __slots__ = ()  #210 (line in Coconut source)
class QueryParamOf(_coconut_data_fields_QueryParamOf[_coconut_typevar_S_6, _coconut_typevar_C_6],  #210 (line in Coconut source)
    Combinator[_coconut_typevar_S_6, _coconut_typevar_C_6], _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #214 (line in Coconut source)
    """
    data QueryParam' mods sym a
    -- what a QueryParam is
    """  #218 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('mods', 'paramName', 'paramType')  #210 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        mods: Modifiers  #210 (line in Coconut source)
        paramName: str  #210 (line in Coconut source)
        paramType: T.Any  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, paramName, paramType,) = _coconut.data_field_getters(3)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    linkArgs = 1  #219 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'paramName', 'paramType'))  #219 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #222 (line in Coconut source)

def QueryParam(name: str, tp: TypeForm[_coconut_typevar_A_8]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],])]:  #222 (line in Coconut source)
    """
    type QueryParam = QueryParam' '[Optional, Strict]
    -- ?name=value, or nothing if it isn't there
    """  #226 (line in Coconut source)
    return QueryParamOf([Optional, Strict], name, tp)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam)  #222 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #231 (line in Coconut source)

@T.overload  #230 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_9]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_9],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_9],])]:  # pyright: ignore[reportOverlappingOverload]  #231 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #230 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #233 (line in Coconut source)

@T.overload  #232 (line in Coconut source)
def QueryParam_(  #233 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], Description])],  #234 (line in Coconut source)
    name: str,  #235 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10]  #236 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[_coconut_typevar_A_10,]), (_coconut.typing.Tuple[_coconut_typevar_A_10,])]:  #237 (line in Coconut source)
    ...  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #232 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #239 (line in Coconut source)

@T.overload  #238 (line in Coconut source)
def QueryParam_(  #239 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient], Description])],  #240 (line in Coconut source)
    name: str,  #241 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11]  #242 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_11]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_11],])]:  #243 (line in Coconut source)
    ...  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #238 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #245 (line in Coconut source)

@T.overload  #244 (line in Coconut source)
def QueryParam_(  #245 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient], Description])],  #246 (line in Coconut source)
    name: str,  #247 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12]  #248 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_12],]), (_coconut.typing.Tuple[_coconut_typevar_A_12,])]:  #249 (line in Coconut source)
    ...  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #244 (line in Coconut source)


def QueryParam_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #252 (line in Coconut source)
    """
    data QueryParam' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- QueryParam_([Required], "page", int) is an int (see Servant.API.Modifiers)
    """  #256 (line in Coconut source)
    return QueryParamOf(mods, name, tp)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #252 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #260 (line in Coconut source)
if TYPE_CHECKING:  #260 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_13]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #260 (line in Coconut source)
        __match_args__ = ('paramName', 'paramType')  #260 (line in Coconut source)
        def __new__(cls,  #260 (line in Coconut source)
            paramName: 'str',  #261 (line in Coconut source)
            paramType: 'TypeForm[_coconut_typevar_A_13]'):  #262 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #260 (line in Coconut source)
        @_coconut.property  #260 (line in Coconut source)
        def paramName(self) -> 'str':  #260 (line in Coconut source)
            raise _coconut.NotImplementedError()  #260 (line in Coconut source)
        @_coconut.property  #260 (line in Coconut source)
        def paramType(self) -> 'TypeForm[_coconut_typevar_A_13]':  #260 (line in Coconut source)
            raise _coconut.NotImplementedError()  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.NamedTuple("QueryParams", [("paramName", 'str'), ("paramType", 'TypeForm[_coconut_typevar_A_13]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #260 (line in Coconut source)
        __slots__ = ()  #260 (line in Coconut source)
class QueryParams(_coconut_data_fields_QueryParams[_coconut_typevar_A_13],  #260 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_13]], T.Tuple[T.Sequence[_coconut_typevar_A_13]]], _coconut.typing.Generic[_coconut_typevar_A_13]):  #263 (line in Coconut source)
    """
    data QueryParams (sym :: Symbol) (a :: Type)
    -- all of ?name=value&name=value (or name[]=value)
    """  #267 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('paramName', 'paramType')  #260 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #260 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #260 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        paramName: str  #260 (line in Coconut source)
        paramType: TypeForm[_coconut_typevar_A_13]  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName, paramType,) = _coconut.data_field_getters(2)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    linkArgs = 1  #268 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName', 'paramType'))  #268 (line in Coconut source)

class QueryFlag(_coconut.typing.NamedTuple("QueryFlag", [("paramName", 'str')]), Combinator[T.Tuple[bool], T.Tuple[bool]]):  #271 (line in Coconut source)
    """
    data QueryFlag (sym :: Symbol)
    -- whether there's a ?name (without a value, or with "true" or "1")
    """  #275 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('paramName',)  #271 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #271 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #271 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        paramName: str  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName,) = _coconut.data_field_getters(1)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    linkArgs = 1  #276 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName',))  #276 (line in Coconut source)

class QueryString(_coconut.collections.namedtuple("QueryString", ()), Combinator[T.Tuple[Query], T.Tuple[Query]]):  #279 (line in Coconut source)
    """
    data QueryString
    -- all of the query string, whatever is in it
    """  #283 (line in Coconut source)


    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ()  #279 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #279 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #279 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)

_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #286 (line in Coconut source)
if TYPE_CHECKING:  #286 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #286 (line in Coconut source)
        __match_args__ = ('mods', 'headerName', 'headerType')  #286 (line in Coconut source)
        def __new__(cls,  #286 (line in Coconut source)
            mods: 'Modifiers',  #287 (line in Coconut source)
            headerName: 'str',  #288 (line in Coconut source)
            headerType: 'T.Any') -> 'HeaderOf[_coconut.typing.Any, _coconut.typing.Any]':  #289 (line in Coconut source)
            raise _coconut.NotImplementedError()  #286 (line in Coconut source)
        @_coconut.property  #286 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #286 (line in Coconut source)
            raise _coconut.NotImplementedError()  #286 (line in Coconut source)
        @_coconut.property  #286 (line in Coconut source)
        def headerName(self) -> 'str':  #286 (line in Coconut source)
            raise _coconut.NotImplementedError()  #286 (line in Coconut source)
        @_coconut.property  #286 (line in Coconut source)
        def headerType(self) -> 'T.Any':  #286 (line in Coconut source)
            raise _coconut.NotImplementedError()  #286 (line in Coconut source)
else:  #286 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.NamedTuple("HeaderOf", [("mods", 'Modifiers'), ("headerName", 'str'), ("headerType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #286 (line in Coconut source)
        __slots__ = ()  #286 (line in Coconut source)
class HeaderOf(_coconut_data_fields_HeaderOf[_coconut_typevar_S_7, _coconut_typevar_C_7],  #286 (line in Coconut source)
    Combinator[_coconut_typevar_S_7, _coconut_typevar_C_7], _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #290 (line in Coconut source)
    """
    data Header' mods sym a
    -- what a Header is
    """  #294 (line in Coconut source)


    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ('mods', 'headerName', 'headerType')  #286 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        mods: Modifiers  #286 (line in Coconut source)
        headerName: str  #286 (line in Coconut source)
        headerType: T.Any  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, headerName, headerType,) = _coconut.data_field_getters(3)  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'headerName', 'headerType'))  #286 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #297 (line in Coconut source)

def Header(name: str, tp: TypeForm[_coconut_typevar_A_14]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],])]:  #297 (line in Coconut source)
    """
    type Header = Header' '[Optional, Strict]
    -- a header of the request, or nothing if it isn't there
    """  #301 (line in Coconut source)
    return HeaderOf([Optional, Strict], name, tp)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header)  #297 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #306 (line in Coconut source)

@T.overload  #305 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_15]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_15],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_15],])]:  # pyright: ignore[reportOverlappingOverload]  #306 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #305 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #308 (line in Coconut source)

@T.overload  #307 (line in Coconut source)
def Header_(  #308 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], Description])],  #309 (line in Coconut source)
    name: str,  #310 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_16]  #311 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[_coconut_typevar_A_16,]), (_coconut.typing.Tuple[_coconut_typevar_A_16,])]:  #312 (line in Coconut source)
    ...  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #307 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #314 (line in Coconut source)

@T.overload  #313 (line in Coconut source)
def Header_(  #314 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient], Description])],  #315 (line in Coconut source)
    name: str,  #316 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_17]  #317 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_17]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_17],])]:  #318 (line in Coconut source)
    ...  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #313 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #320 (line in Coconut source)

@T.overload  #319 (line in Coconut source)
def Header_(  #320 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient], Description])],  #321 (line in Coconut source)
    name: str,  #322 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_18]  #323 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_18],]), (_coconut.typing.Tuple[_coconut_typevar_A_18,])]:  #324 (line in Coconut source)
    ...  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #319 (line in Coconut source)


def Header_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #327 (line in Coconut source)
    """
    data Header' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    """  #330 (line in Coconut source)
    return HeaderOf(mods, name, tp)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #327 (line in Coconut source)


class Host(_coconut.typing.NamedTuple("Host", [("hostName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #334 (line in Coconut source)
    """
    data Host (sym :: Symbol)
    -- only for requests to this host
    """  #338 (line in Coconut source)
    __slots__ = ()  #334 (line in Coconut source)
    _coconut_is_data = True  #334 (line in Coconut source)
    __match_args__ = ('hostName',)  #334 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #334 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #334 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #334 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #334 (line in Coconut source)
    def __eq__(self, other):  #334 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #334 (line in Coconut source)
    def __hash__(self):  #334 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #334 (line in Coconut source)
    if not TYPE_CHECKING:  #334 (line in Coconut source)
        hostName: str  #334 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #334 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #334 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #334 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #334 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #334 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hostName,) = _coconut.data_field_getters(1)  #334 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #334 (line in Coconut source)
    serverArgs = 0  #339 (line in Coconut source)
    clientArgs = 0  #340 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hostName',))  #340 (line in Coconut source)

_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #343 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #343 (line in Coconut source)
if TYPE_CHECKING:  #343 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.Tuple['Modifiers', 'ContentTypes', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #343 (line in Coconut source)
        __match_args__ = ('mods', 'contentTypes', 'bodyType')  #343 (line in Coconut source)
        def __new__(cls,  #343 (line in Coconut source)
            mods: 'Modifiers',  #344 (line in Coconut source)
            contentTypes: 'ContentTypes',  #345 (line in Coconut source)
            bodyType: 'T.Any') -> 'ReqBodyOf[_coconut.typing.Any, _coconut.typing.Any]':  #346 (line in Coconut source)
            raise _coconut.NotImplementedError()  #343 (line in Coconut source)
        @_coconut.property  #343 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #343 (line in Coconut source)
            raise _coconut.NotImplementedError()  #343 (line in Coconut source)
        @_coconut.property  #343 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #343 (line in Coconut source)
            raise _coconut.NotImplementedError()  #343 (line in Coconut source)
        @_coconut.property  #343 (line in Coconut source)
        def bodyType(self) -> 'T.Any':  #343 (line in Coconut source)
            raise _coconut.NotImplementedError()  #343 (line in Coconut source)
else:  #343 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.NamedTuple("ReqBodyOf", [("mods", 'Modifiers'), ("contentTypes", 'ContentTypes'), ("bodyType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #343 (line in Coconut source)
        __slots__ = ()  #343 (line in Coconut source)
class ReqBodyOf(_coconut_data_fields_ReqBodyOf[_coconut_typevar_S_8, _coconut_typevar_C_8],  #343 (line in Coconut source)
    Combinator[_coconut_typevar_S_8, _coconut_typevar_C_8], _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #347 (line in Coconut source)
    """
    data ReqBody' mods contentTypes a
    -- what a ReqBody is
    """  #351 (line in Coconut source)


    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ('mods', 'contentTypes', 'bodyType')  #343 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        mods: Modifiers  #343 (line in Coconut source)
        contentTypes: ContentTypes  #343 (line in Coconut source)
        bodyType: T.Any  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, contentTypes, bodyType,) = _coconut.data_field_getters(3)  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'contentTypes', 'bodyType'))  #343 (line in Coconut source)

if TYPE_CHECKING:  #354 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #354 (line in Coconut source)
    def ReqBody(ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_19]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_19,]), (_coconut.typing.Tuple[_coconut_typevar_A_19,])]:  #354 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #354 (line in Coconut source)

        return ReqBodyOf([Required, Strict], ctypes, tp)  #360 (line in Coconut source)


else:  #354 (line in Coconut source)
    @_coconut_match_params('0 ctypes, tp', {"ctypes": 'ContentTypes'})  #354 (line in Coconut source)
    def ReqBody(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #354 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        if not _coconut_match_check_1:  #360 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #360 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #360 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_4  #360 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_1 = True  #360 (line in Coconut source)
            if _coconut_match_check_1:  #360 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #360 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #360 (line in Coconut source)

                return ReqBodyOf([Required, Strict], ctypes, tp)  #360 (line in Coconut source)



        if _coconut_match_check_1 is False:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ReqBody[A]', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)




_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #364 (line in Coconut source)

@T.overload  #363 (line in Coconut source)
def ReqBody_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Strict], T.Type[Required], Description])], ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_20]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_20,]), (_coconut.typing.Tuple[_coconut_typevar_A_20,])]:  # pyright: ignore[reportOverlappingOverload]  #364 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #363 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #366 (line in Coconut source)

@T.overload  #365 (line in Coconut source)
def ReqBody_(  #366 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required], Description])],  #367 (line in Coconut source)
    ctypes: ContentTypes,  #368 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_21]  #369 (line in Coconut source)
    ) -> ReqBodyOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_21],]), (_coconut.typing.Tuple[_coconut_typevar_A_21,])]:  #370 (line in Coconut source)
    ...  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #365 (line in Coconut source)


def ReqBody_(mods: Modifiers, ctypes: ContentTypes, tp: T.Any) -> T.Any:  #373 (line in Coconut source)
    """
    data ReqBody' (mods :: [Type]) (contentTypes :: [Type]) (a :: Type)
    -- ReqBody_([Lenient], [JSON], User) is an Either, for a handler that wants
    --  to know about the ones that can't be parsed
    """  #378 (line in Coconut source)
    return ReqBodyOf(mods, ctypes, tp)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #373 (line in Coconut source)


class RemoteHost(_coconut.collections.namedtuple("RemoteHost", ()), Combinator[T.Tuple[SockAddr], T.Tuple[()]]):  #382 (line in Coconut source)
    """
    data RemoteHost
    -- gives the handler the address that the request is from
    """  #386 (line in Coconut source)
    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ()  #382 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #382 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #382 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)
    clientArgs = 0  #387 (line in Coconut source)


class IsSecure(_coconut.collections.namedtuple("IsSecure", ()), Combinator[T.Tuple[bool], T.Tuple[()]]):  #390 (line in Coconut source)
    """
    data IsSecure = Secure | NotSecure
    -- gives the handler whether the request came over HTTPS
    """  #394 (line in Coconut source)
    __slots__ = ()  #390 (line in Coconut source)
    _coconut_is_data = True  #390 (line in Coconut source)
    __match_args__ = ()  #390 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #390 (line in Coconut source)
    def __eq__(self, other):  #390 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #390 (line in Coconut source)
    def __hash__(self):  #390 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #390 (line in Coconut source)
    if not TYPE_CHECKING:  #390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #390 (line in Coconut source)
    clientArgs = 0  #395 (line in Coconut source)


class HttpVersion(_coconut.collections.namedtuple("HttpVersion", ()), Combinator[T.Tuple[_HttpVersion], T.Tuple[()]]):  #398 (line in Coconut source)
    """
    data HttpVersion = HttpVersion {httpMajor :: Int, httpMinor :: Int}
    -- gives the handler the request's version of HTTP
    """  #402 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ()  #398 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)
    clientArgs = 0  #403 (line in Coconut source)


class Vault(_coconut.collections.namedtuple("Vault", ()), Combinator[T.Tuple[_Vault.Vault], T.Tuple[()]]):  #406 (line in Coconut source)
    """
    type Vault = Vault RealWorld
    -- gives the handler what middleware has put in the request's vault
    """  #410 (line in Coconut source)
    __slots__ = ()  #406 (line in Coconut source)
    _coconut_is_data = True  #406 (line in Coconut source)
    __match_args__ = ()  #406 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #406 (line in Coconut source)
    def __eq__(self, other):  #406 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #406 (line in Coconut source)
    def __hash__(self):  #406 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #406 (line in Coconut source)
    if not TYPE_CHECKING:  #406 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #406 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #406 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #406 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #406 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #406 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #406 (line in Coconut source)
    clientArgs = 0  #411 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #414 (line in Coconut source)
if TYPE_CHECKING:  #414 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_22]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #414 (line in Coconut source)
        __match_args__ = ('resourceType',)  #414 (line in Coconut source)
        def __new__(cls, resourceType: 'TypeForm[_coconut_typevar_A_22]'):  #414 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #414 (line in Coconut source)
        @_coconut.property  #414 (line in Coconut source)
        def resourceType(self) -> 'TypeForm[_coconut_typevar_A_22]':  #414 (line in Coconut source)
            raise _coconut.NotImplementedError()  #414 (line in Coconut source)
else:  #414 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.NamedTuple("WithResource", [("resourceType", 'TypeForm[_coconut_typevar_A_22]')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #414 (line in Coconut source)
        __slots__ = ()  #414 (line in Coconut source)
class WithResource(_coconut_data_fields_WithResource[_coconut_typevar_A_22], Combinator[T.Tuple[_coconut_typevar_A_22], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_22]):  #414 (line in Coconut source)
    """
    data WithResource res
    -- gives the handler something from the Acquire in the context (see
    --  Resource, in Servant.Server), which is freed once it's done
    """  #419 (line in Coconut source)
    __slots__ = ()  #414 (line in Coconut source)
    _coconut_is_data = True  #414 (line in Coconut source)
    __match_args__ = ('resourceType',)  #414 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #414 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #414 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #414 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #414 (line in Coconut source)
    def __eq__(self, other):  #414 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #414 (line in Coconut source)
    def __hash__(self):  #414 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #414 (line in Coconut source)
    if not TYPE_CHECKING:  #414 (line in Coconut source)
        resourceType: TypeForm[_coconut_typevar_A_22]  #414 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #414 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #414 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #414 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #414 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #414 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resourceType,) = _coconut.data_field_getters(1)  #414 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #414 (line in Coconut source)
    clientArgs = 0  #420 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resourceType',))  #420 (line in Coconut source)

class Summary(_coconut.typing.NamedTuple("Summary", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #423 (line in Coconut source)
    """
    data Summary (sym :: Symbol)
    -- a few words on what a route is for
    """  #427 (line in Coconut source)
    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('description',)  #423 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #423 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #423 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        description: str  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)
    serverArgs = 0  #428 (line in Coconut source)
    clientArgs = 0  #429 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #429 (line in Coconut source)

class Description(_coconut.typing.NamedTuple("Description", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]], Modifier):  #432 (line in Coconut source)
    """
    data Description (sym :: Symbol)
    -- more words on what a route is for, or, as one of its modifiers, on what an
    --  argument is: Capture_([Description("Which user")], "id", int)
    """  #437 (line in Coconut source)
    __slots__ = ()  #432 (line in Coconut source)
    _coconut_is_data = True  #432 (line in Coconut source)
    __match_args__ = ('description',)  #432 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #432 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #432 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #432 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #432 (line in Coconut source)
    def __eq__(self, other):  #432 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #432 (line in Coconut source)
    def __hash__(self):  #432 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #432 (line in Coconut source)
    if not TYPE_CHECKING:  #432 (line in Coconut source)
        description: str  #432 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #432 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #432 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #432 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #432 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #432 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #432 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #432 (line in Coconut source)
    serverArgs = 0  #438 (line in Coconut source)
    clientArgs = 0  #439 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #439 (line in Coconut source)

class OperationId(_coconut.typing.NamedTuple("OperationId", [("operationId", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #442 (line in Coconut source)
    """
    data OperationId (sym :: Symbol)
    -- a name for a route, which programs that are made from a description of
    --  the API call it
    """  #447 (line in Coconut source)
    __slots__ = ()  #442 (line in Coconut source)
    _coconut_is_data = True  #442 (line in Coconut source)
    __match_args__ = ('operationId',)  #442 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #442 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #442 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #442 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #442 (line in Coconut source)
    def __eq__(self, other):  #442 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #442 (line in Coconut source)
    def __hash__(self):  #442 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #442 (line in Coconut source)
    if not TYPE_CHECKING:  #442 (line in Coconut source)
        operationId: str  #442 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #442 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #442 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #442 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #442 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #442 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operationId,) = _coconut.data_field_getters(1)  #442 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #442 (line in Coconut source)
    serverArgs = 0  #448 (line in Coconut source)
    clientArgs = 0  #449 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operationId',))  #449 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #452 (line in Coconut source)
if TYPE_CHECKING:  #452 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #452 (line in Coconut source)
        __match_args__ = ('fragmentType',)  #452 (line in Coconut source)
        def __new__(cls, fragmentType: 'TypeForm[_coconut_typevar_A_23]'):  #452 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #452 (line in Coconut source)
        @_coconut.property  #452 (line in Coconut source)
        def fragmentType(self) -> 'TypeForm[_coconut_typevar_A_23]':  #452 (line in Coconut source)
            raise _coconut.NotImplementedError()  #452 (line in Coconut source)
else:  #452 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.NamedTuple("Fragment", [("fragmentType", 'TypeForm[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #452 (line in Coconut source)
        __slots__ = ()  #452 (line in Coconut source)
class Fragment(_coconut_data_fields_Fragment[_coconut_typevar_A_23], Combinator[T.Tuple[()], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_23]):  #452 (line in Coconut source)
    """
    data Fragment (a :: Type)
    -- what comes after the # in a link. (Browsers don't send it, so it's only
    --  an argument in Servant.Links.)
    """  #457 (line in Coconut source)
    __slots__ = ()  #452 (line in Coconut source)
    _coconut_is_data = True  #452 (line in Coconut source)
    __match_args__ = ('fragmentType',)  #452 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #452 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #452 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #452 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #452 (line in Coconut source)
    def __eq__(self, other):  #452 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #452 (line in Coconut source)
    def __hash__(self):  #452 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #452 (line in Coconut source)
    if not TYPE_CHECKING:  #452 (line in Coconut source)
        fragmentType: TypeForm[_coconut_typevar_A_23]  #452 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #452 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #452 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #452 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #452 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #452 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragmentType,) = _coconut.data_field_getters(1)  #452 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #452 (line in Coconut source)
    serverArgs = 0  #458 (line in Coconut source)
    clientArgs = 0  #459 (line in Coconut source)
    linkArgs = 1  #460 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragmentType',))  #460 (line in Coconut source)

class WithNamedContext(_coconut.typing.NamedTuple("WithNamedContext", [("contextName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #463 (line in Coconut source)
    """
    data WithNamedContext (name :: Symbol) (subContext :: [Type]) subApi
    -- WithNamedContext("admin") / api uses what's in the context's
    --  NamedContext("admin", ...) for the API
    """  #468 (line in Coconut source)
    __slots__ = ()  #463 (line in Coconut source)
    _coconut_is_data = True  #463 (line in Coconut source)
    __match_args__ = ('contextName',)  #463 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #463 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #463 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #463 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #463 (line in Coconut source)
    def __eq__(self, other):  #463 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #463 (line in Coconut source)
    def __hash__(self):  #463 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #463 (line in Coconut source)
    if not TYPE_CHECKING:  #463 (line in Coconut source)
        contextName: str  #463 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #463 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #463 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #463 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #463 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #463 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contextName,) = _coconut.data_field_getters(1)  #463 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #463 (line in Coconut source)
    serverArgs = 0  #469 (line in Coconut source)
    clientArgs = 0  #470 (line in Coconut source)


# Authentication:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contextName',))  #470 (line in Coconut source)

class BasicAuthData(_coconut.typing.NamedTuple("BasicAuthData", [("basicAuthUsername", 'bytes'), ("basicAuthPassword", 'bytes')])):  #476 (line in Coconut source)
    """
    data BasicAuthData = BasicAuthData {basicAuthUsername :: ByteString, basicAuthPassword :: ByteString}
    """  #479 (line in Coconut source)

    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('basicAuthUsername', 'basicAuthPassword')  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        basicAuthUsername: bytes  #476 (line in Coconut source)
        basicAuthPassword: bytes  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (basicAuthUsername, basicAuthPassword,) = _coconut.data_field_getters(2)  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)

    def __repr__(self) -> str:  #481 (line in Coconut source)
        return f"BasicAuthData({self.basicAuthUsername!r}, <REDACTED>)"  #481 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('basicAuthUsername', 'basicAuthPassword'))  #481 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #484 (line in Coconut source)
if TYPE_CHECKING:  #484 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_24]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_24]):  #484 (line in Coconut source)
        __match_args__ = ('realm', 'userType')  #484 (line in Coconut source)
        def __new__(cls,  #484 (line in Coconut source)
            realm: 'str',  #485 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_24]'):  #486 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #484 (line in Coconut source)
        @_coconut.property  #484 (line in Coconut source)
        def realm(self) -> 'str':  #484 (line in Coconut source)
            raise _coconut.NotImplementedError()  #484 (line in Coconut source)
        @_coconut.property  #484 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_24]':  #484 (line in Coconut source)
            raise _coconut.NotImplementedError()  #484 (line in Coconut source)
else:  #484 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.NamedTuple("BasicAuth", [("realm", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_24]')]), _coconut.typing.Generic[_coconut_typevar_A_24]):  #484 (line in Coconut source)
        __slots__ = ()  #484 (line in Coconut source)
class BasicAuth(_coconut_data_fields_BasicAuth[_coconut_typevar_A_24],  #484 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_24], T.Tuple[BasicAuthData]], _coconut.typing.Generic[_coconut_typevar_A_24]):  #487 (line in Coconut source)
    """
    data BasicAuth (realm :: Symbol) (userData :: Type)
    -- a name and password, that a BasicAuthCheck in the context turns into a
    --  user. A client has a BasicAuthData as its argument.
    """  #492 (line in Coconut source)


    __slots__ = ()  #484 (line in Coconut source)
    _coconut_is_data = True  #484 (line in Coconut source)
    __match_args__ = ('realm', 'userType')  #484 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #484 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #484 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #484 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #484 (line in Coconut source)
    def __eq__(self, other):  #484 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #484 (line in Coconut source)
    def __hash__(self):  #484 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #484 (line in Coconut source)
    if not TYPE_CHECKING:  #484 (line in Coconut source)
        realm: str  #484 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_24]  #484 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #484 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #484 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #484 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #484 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #484 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (realm, userType,) = _coconut.data_field_getters(2)  #484 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #484 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('realm', 'userType'))  #484 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #495 (line in Coconut source)
if TYPE_CHECKING:  #495 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.Tuple['_coconut_typevar_A_25', '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_25]):  #495 (line in Coconut source)
        __match_args__ = ('authClientData', 'authenticate')  #495 (line in Coconut source)
        def __new__(cls, authClientData: '_coconut_typevar_A_25', authenticate: '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]'):  #495 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #495 (line in Coconut source)
        @_coconut.property  #495 (line in Coconut source)
        def authClientData(self) -> '_coconut_typevar_A_25':  #495 (line in Coconut source)
            raise _coconut.NotImplementedError()  #495 (line in Coconut source)
        @_coconut.property  #495 (line in Coconut source)
        def authenticate(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]':  #495 (line in Coconut source)
            raise _coconut.NotImplementedError()  #495 (line in Coconut source)
else:  #495 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.NamedTuple("AuthenticatedRequest", [("authClientData", '_coconut_typevar_A_25'), ("authenticate", '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_25]):  #495 (line in Coconut source)
        __slots__ = ()  #495 (line in Coconut source)
class AuthenticatedRequest(_coconut_data_fields_AuthenticatedRequest[_coconut_typevar_A_25], _coconut.typing.Generic[_coconut_typevar_A_25]):  #495 (line in Coconut source)
    """
    newtype AuthenticatedRequest a = AuthenticatedRequest {unAuthReq :: (AuthClientData a, AuthClientData a -> Request -> Request)}
    -- see mkAuthenticatedRequest
    """  #499 (line in Coconut source)


    __slots__ = ()  #495 (line in Coconut source)
    _coconut_is_data = True  #495 (line in Coconut source)
    __match_args__ = ('authClientData', 'authenticate')  #495 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #495 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #495 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #495 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #495 (line in Coconut source)
    def __eq__(self, other):  #495 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #495 (line in Coconut source)
    def __hash__(self):  #495 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #495 (line in Coconut source)
    if not TYPE_CHECKING:  #495 (line in Coconut source)
        authClientData: _coconut_typevar_A_25  #495 (line in Coconut source)
        authenticate: _coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]  #495 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #495 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #495 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #495 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #495 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #495 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authClientData, authenticate,) = _coconut.data_field_getters(2)  #495 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #495 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authClientData', 'authenticate'))  #495 (line in Coconut source)

_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #502 (line in Coconut source)
if TYPE_CHECKING:  #502 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_26]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_26]):  #502 (line in Coconut source)
        __match_args__ = ('tag', 'userType')  #502 (line in Coconut source)
        def __new__(cls,  #502 (line in Coconut source)
            tag: 'str',  #503 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_26]'):  #504 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #502 (line in Coconut source)
        @_coconut.property  #502 (line in Coconut source)
        def tag(self) -> 'str':  #502 (line in Coconut source)
            raise _coconut.NotImplementedError()  #502 (line in Coconut source)
        @_coconut.property  #502 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_26]':  #502 (line in Coconut source)
            raise _coconut.NotImplementedError()  #502 (line in Coconut source)
else:  #502 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.NamedTuple("AuthProtect", [("tag", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_26]')]), _coconut.typing.Generic[_coconut_typevar_A_26]):  #502 (line in Coconut source)
        __slots__ = ()  #502 (line in Coconut source)
class AuthProtect(_coconut_data_fields_AuthProtect[_coconut_typevar_A_26],  #502 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_26], T.Tuple[AuthenticatedRequest[T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_26]):  #505 (line in Coconut source)
    """
    data AuthProtect (tag :: k)
    -- any other way to turn a request into a user, by an AuthHandler in the
    --  context. A client has an AuthenticatedRequest as its argument.
    """  #510 (line in Coconut source)


# Endpoints:


    __slots__ = ()  #502 (line in Coconut source)
    _coconut_is_data = True  #502 (line in Coconut source)
    __match_args__ = ('tag', 'userType')  #502 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #502 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #502 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #502 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #502 (line in Coconut source)
    def __eq__(self, other):  #502 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #502 (line in Coconut source)
    def __hash__(self):  #502 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #502 (line in Coconut source)
    if not TYPE_CHECKING:  #502 (line in Coconut source)
        tag: str  #502 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_26]  #502 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #502 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #502 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #502 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #502 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #502 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, userType,) = _coconut.data_field_getters(2)  #502 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #502 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'userType'))  #502 (line in Coconut source)

_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #516 (line in Coconut source)
if TYPE_CHECKING:  #516 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.Tuple['StdMethod', 'int', 'ContentTypes', 'TypeForm[_coconut_typevar_A_27]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #516 (line in Coconut source)
        __match_args__ = ('method', 'status', 'contentTypes', 'result')  #516 (line in Coconut source)
        def __new__(cls,  #516 (line in Coconut source)
            method: 'StdMethod',  #517 (line in Coconut source)
            status: 'int',  #518 (line in Coconut source)
            contentTypes: 'ContentTypes',  #519 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_27]'):  #520 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #516 (line in Coconut source)
        @_coconut.property  #516 (line in Coconut source)
        def method(self) -> 'StdMethod':  #516 (line in Coconut source)
            raise _coconut.NotImplementedError()  #516 (line in Coconut source)
        @_coconut.property  #516 (line in Coconut source)
        def status(self) -> 'int':  #516 (line in Coconut source)
            raise _coconut.NotImplementedError()  #516 (line in Coconut source)
        @_coconut.property  #516 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #516 (line in Coconut source)
            raise _coconut.NotImplementedError()  #516 (line in Coconut source)
        @_coconut.property  #516 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_27]':  #516 (line in Coconut source)
            raise _coconut.NotImplementedError()  #516 (line in Coconut source)
else:  #516 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.NamedTuple("Verb", [("method", 'StdMethod'), ("status", 'int'), ("contentTypes", 'ContentTypes'), ("result", 'TypeForm[_coconut_typevar_A_27]')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #516 (line in Coconut source)
        __slots__ = ()  #516 (line in Coconut source)
class Verb(_coconut_data_fields_Verb[_coconut_typevar_A_27],  #516 (line in Coconut source)
    Endpoint[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #521 (line in Coconut source)
    """
    data Verb (method :: k1) (statusCode :: Nat) (contentTypes :: [Type]) (a :: Type)
    -- Get([JSON], User) is Verb(GET(), 200, [JSON], User)
    """  #525 (line in Coconut source)


    __slots__ = ()  #516 (line in Coconut source)
    _coconut_is_data = True  #516 (line in Coconut source)
    __match_args__ = ('method', 'status', 'contentTypes', 'result')  #516 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #516 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #516 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #516 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #516 (line in Coconut source)
    def __eq__(self, other):  #516 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #516 (line in Coconut source)
    def __hash__(self):  #516 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #516 (line in Coconut source)
    if not TYPE_CHECKING:  #516 (line in Coconut source)
        method: StdMethod  #516 (line in Coconut source)
        status: int  #516 (line in Coconut source)
        contentTypes: ContentTypes  #516 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_27]  #516 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #516 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #516 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #516 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #516 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #516 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, contentTypes, result,) = _coconut.data_field_getters(4)  #516 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #516 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'contentTypes', 'result'))  #516 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #534 (line in Coconut source)
class VerbOf(_coconut.typing.NamedTuple("VerbOf", [("method", 'StdMethod'), ("status", 'int')])):  #528 (line in Coconut source)
    """
    What makes a Verb with this method and status: Get([JSON], User). The type
    can be WithHeaders([...], User), and NoContent if there isn't anything.
    """  #532 (line in Coconut source)

    __slots__ = ()  #528 (line in Coconut source)
    _coconut_is_data = True  #528 (line in Coconut source)
    __match_args__ = ('method', 'status')  #528 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #528 (line in Coconut source)
    def __eq__(self, other):  #528 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #528 (line in Coconut source)
    def __hash__(self):  #528 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #528 (line in Coconut source)
    if not TYPE_CHECKING:  #528 (line in Coconut source)
        method: StdMethod  #528 (line in Coconut source)
        status: int  #528 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #528 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #528 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #528 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #528 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #528 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status,) = _coconut.data_field_getters(2)  #528 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #528 (line in Coconut source)

    if TYPE_CHECKING:  #534 (line in Coconut source)
        @_coconut.typing.overload  #534 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: TypeForm[_coconut_typevar_A_28]) -> Verb[_coconut_typevar_A_28]:  #534 (line in Coconut source)

            return Verb(  #538 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #539 (line in Coconut source)


#: type Get = Verb 'GET 200
        @_coconut.typing.overload  #534 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: T.Any) -> Verb[T.Any]:  #534 (line in Coconut source)

            return Verb(  #538 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #539 (line in Coconut source)



        def __call__(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #534 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #534 (line in Coconut source)
    else:  #534 (line in Coconut source)
        @_coconut_match_params('0 self, contentTypes, result')  #534 (line in Coconut source)
        def __call__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #534 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #534 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #534 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #534 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #534 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #534 (line in Coconut source)
            if not _coconut_match_check_2:  #538 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("contentTypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #538 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #538 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contentTypes")  #538 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #538 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #538 (line in Coconut source)
                    _coconut_match_set_name_contentTypes = _coconut_match_temp_7  #538 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #538 (line in Coconut source)
                    if not _coconut_match_kwargs:  #538 (line in Coconut source)
                        _coconut_match_check_2 = True  #538 (line in Coconut source)
                if _coconut_match_check_2:  #538 (line in Coconut source)
                    self = _coconut_match_set_name_self  #538 (line in Coconut source)
                    contentTypes = _coconut_match_set_name_contentTypes  #538 (line in Coconut source)
                    result = _coconut_match_set_name_result  #538 (line in Coconut source)

                    return Verb(  #538 (line in Coconut source)
                        self.method, self.status, contentTypes, result)  #539 (line in Coconut source)




            if _coconut_match_check_2 is False:  #534 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __call__[A]', _coconut_match_args, _coconut_match_kwargs)  #534 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status'))  #538 (line in Coconut source)

Get = VerbOf(GET(), 200)  #544 (line in Coconut source)
#: type Post = Verb 'POST 200
Post = VerbOf(POST(), 200)  #546 (line in Coconut source)
#: type Put = Verb 'PUT 200
Put = VerbOf(PUT(), 200)  #548 (line in Coconut source)
#: type Delete = Verb 'DELETE 200
Delete = VerbOf(DELETE(), 200)  #550 (line in Coconut source)
#: type Patch = Verb 'PATCH 200
Patch = VerbOf(PATCH(), 200)  #552 (line in Coconut source)
#: type PostCreated = Verb 'POST 201
PostCreated = VerbOf(POST(), 201)  #554 (line in Coconut source)
#: type PutCreated = Verb 'PUT 201
PutCreated = VerbOf(PUT(), 201)  #556 (line in Coconut source)
#: type GetAccepted = Verb 'GET 202
GetAccepted = VerbOf(GET(), 202)  #558 (line in Coconut source)
#: type PostAccepted = Verb 'POST 202
PostAccepted = VerbOf(POST(), 202)  #560 (line in Coconut source)
#: type DeleteAccepted = Verb 'DELETE 202
DeleteAccepted = VerbOf(DELETE(), 202)  #562 (line in Coconut source)
#: type PatchAccepted = Verb 'PATCH 202
PatchAccepted = VerbOf(PATCH(), 202)  #564 (line in Coconut source)
#: type PutAccepted = Verb 'PUT 202
PutAccepted = VerbOf(PUT(), 202)  #566 (line in Coconut source)
#: type GetNonAuthoritative = Verb 'GET 203
GetNonAuthoritative = VerbOf(GET(), 203)  #568 (line in Coconut source)
#: type PostNonAuthoritative = Verb 'POST 203
PostNonAuthoritative = VerbOf(POST(), 203)  #570 (line in Coconut source)
#: type DeleteNonAuthoritative = Verb 'DELETE 203
DeleteNonAuthoritative = VerbOf(DELETE(), 203)  #572 (line in Coconut source)
#: type PatchNonAuthoritative = Verb 'PATCH 203
PatchNonAuthoritative = VerbOf(PATCH(), 203)  #574 (line in Coconut source)
#: type PutNonAuthoritative = Verb 'PUT 203
PutNonAuthoritative = VerbOf(PUT(), 203)  #576 (line in Coconut source)
#: type GetResetContent = Verb 'GET 205
GetResetContent = VerbOf(GET(), 205)  #578 (line in Coconut source)
#: type PostResetContent = Verb 'POST 205
PostResetContent = VerbOf(POST(), 205)  #580 (line in Coconut source)
#: type GetPartialContent = Verb 'GET 206
GetPartialContent = VerbOf(GET(), 206)  #582 (line in Coconut source)


class NoContentVerb(_coconut.typing.NamedTuple("NoContentVerb", [("method", 'StdMethod')]), Endpoint[NoContent]):  #585 (line in Coconut source)
    """
    data NoContentVerb (method :: k1)
    -- a status of 204, and no body, whatever the request accepts
    """  #589 (line in Coconut source)


#: type GetNoContent = NoContentVerb 'GET
    __slots__ = ()  #585 (line in Coconut source)
    _coconut_is_data = True  #585 (line in Coconut source)
    __match_args__ = ('method',)  #585 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #585 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #585 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #585 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #585 (line in Coconut source)
    def __eq__(self, other):  #585 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #585 (line in Coconut source)
    def __hash__(self):  #585 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #585 (line in Coconut source)
    if not TYPE_CHECKING:  #585 (line in Coconut source)
        method: StdMethod  #585 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #585 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #585 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #585 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #585 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #585 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #585 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #585 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #585 (line in Coconut source)

GetNoContent = NoContentVerb(GET())  #593 (line in Coconut source)
#: type PostNoContent = NoContentVerb 'POST
PostNoContent = NoContentVerb(POST())  #595 (line in Coconut source)
#: type DeleteNoContent = NoContentVerb 'DELETE
DeleteNoContent = NoContentVerb(DELETE())  #597 (line in Coconut source)
#: type PatchNoContent = NoContentVerb 'PATCH
PatchNoContent = NoContentVerb(PATCH())  #599 (line in Coconut source)
#: type PutNoContent = NoContentVerb 'PUT
PutNoContent = NoContentVerb(PUT())  #601 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #604 (line in Coconut source)
if TYPE_CHECKING:  #604 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.Tuple['int', '_coconut_typevar_A_29'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_29]):  #604 (line in Coconut source)
        __match_args__ = ('status', 'result')  #604 (line in Coconut source)
        def __new__(cls, status: 'int', result: '_coconut_typevar_A_29'):  #604 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #604 (line in Coconut source)
        @_coconut.property  #604 (line in Coconut source)
        def status(self) -> 'int':  #604 (line in Coconut source)
            raise _coconut.NotImplementedError()  #604 (line in Coconut source)
        @_coconut.property  #604 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_29':  #604 (line in Coconut source)
            raise _coconut.NotImplementedError()  #604 (line in Coconut source)
else:  #604 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.NamedTuple("WithStatus", [("status", 'int'), ("result", '_coconut_typevar_A_29')]), _coconut.typing.Generic[_coconut_typevar_A_29]):  #604 (line in Coconut source)
        __slots__ = ()  #604 (line in Coconut source)
class WithStatus(_coconut_data_fields_WithStatus[_coconut_typevar_A_29], _coconut.typing.Generic[_coconut_typevar_A_29]):  #604 (line in Coconut source)
    """
    newtype WithStatus (k :: Nat) a = WithStatus a
    -- a UVerb's result: one of its statuses, and a value of that one's type
    """  #608 (line in Coconut source)


    __slots__ = ()  #604 (line in Coconut source)
    _coconut_is_data = True  #604 (line in Coconut source)
    __match_args__ = ('status', 'result')  #604 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #604 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #604 (line in Coconut source)
    def __eq__(self, other):  #604 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #604 (line in Coconut source)
    def __hash__(self):  #604 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #604 (line in Coconut source)
    if not TYPE_CHECKING:  #604 (line in Coconut source)
        status: int  #604 (line in Coconut source)
        result: _coconut_typevar_A_29  #604 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #604 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #604 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #604 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #604 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #604 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, result,) = _coconut.data_field_getters(2)  #604 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #604 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'result'))  #604 (line in Coconut source)

class UVerb(_coconut.typing.NamedTuple("UVerb", [("method", 'StdMethod'), ("contentTypes", 'ContentTypes'), ("results", 'T.Mapping[int, T.Any]')]),  #611 (line in Coconut source)
    Endpoint[WithStatus[T.Any]]):  #615 (line in Coconut source)
    """
    data UVerb (method :: StdMethod) (contentTypes :: [Type]) (as :: [Type])
    -- results of several types, one for each status:
    --  UVerb(GET(), [JSON], {200: User, 303: WithHeaders([...], NoContent), 404: str}),
    --  whose handler ends with WithStatus(200, user)
    """  #621 (line in Coconut source)


    __slots__ = ()  #611 (line in Coconut source)
    _coconut_is_data = True  #611 (line in Coconut source)
    __match_args__ = ('method', 'contentTypes', 'results')  #611 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #611 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #611 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #611 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #611 (line in Coconut source)
    def __eq__(self, other):  #611 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #611 (line in Coconut source)
    def __hash__(self):  #611 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #611 (line in Coconut source)
    if not TYPE_CHECKING:  #611 (line in Coconut source)
        method: StdMethod  #611 (line in Coconut source)
        contentTypes: ContentTypes  #611 (line in Coconut source)
        results: T.Mapping[int, T.Any]  #611 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #611 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #611 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #611 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #611 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #611 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, contentTypes, results,) = _coconut.data_field_getters(3)  #611 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #611 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'contentTypes', 'results'))  #611 (line in Coconut source)

class Raw(_coconut.collections.namedtuple("Raw", ()), Api[Application, T.Callable[[T.Any,], ClientM[Response[bytes]]]]):  #624 (line in Coconut source)
    """
    data Raw
    -- any application of Network.Wai. The path that it's given is what's left
    --  of it. A client has the method as an argument.
    """  #629 (line in Coconut source)


    __slots__ = ()  #624 (line in Coconut source)
    _coconut_is_data = True  #624 (line in Coconut source)
    __match_args__ = ()  #624 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #624 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #624 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #624 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #624 (line in Coconut source)
    def __eq__(self, other):  #624 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #624 (line in Coconut source)
    def __hash__(self):  #624 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #624 (line in Coconut source)
    if not TYPE_CHECKING:  #624 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #624 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #624 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #624 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #624 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #624 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #624 (line in Coconut source)

class EmptyAPI(_coconut.collections.namedtuple("EmptyAPI", ()), Api[T.Any, T.Any]):  #632 (line in Coconut source)
    """
    data EmptyAPI = EmptyAPI
    -- an API that there isn't anything in
    """  #636 (line in Coconut source)


    __slots__ = ()  #632 (line in Coconut source)
    _coconut_is_data = True  #632 (line in Coconut source)
    __match_args__ = ()  #632 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #632 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #632 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #632 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #632 (line in Coconut source)
    def __eq__(self, other):  #632 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #632 (line in Coconut source)
    def __hash__(self):  #632 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #632 (line in Coconut source)
    if not TYPE_CHECKING:  #632 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #632 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #632 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #632 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #632 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #632 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #632 (line in Coconut source)

class NamedRoutes(_coconut.typing.NamedTuple("NamedRoutes", [("routes", 'T.Any')]), Api[T.Any, T.Any]):  #639 (line in Coconut source)
    """
    data NamedRoutes (api :: Type -> Type)
    -- the routes that are attributes of a class. Its server is anything that
    --  has the handlers as attributes, such as another class, and its client is
    --  an object that has the client functions:

        class Users:
            list = Get([JSON], Users)
            get = Capture("id", int) / Get([JSON], User)

        class handlers:
            def list() -> Handler[User[]] = ...
            def get(id: int) -> Handler[User] = ...

        serve("users" / NamedRoutes(Users), handlers)
        client("users" / NamedRoutes(Users)).get(3)
    """  #656 (line in Coconut source)

    __slots__ = ()  #639 (line in Coconut source)
    _coconut_is_data = True  #639 (line in Coconut source)
    __match_args__ = ('routes',)  #639 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #639 (line in Coconut source)
    def __eq__(self, other):  #639 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #639 (line in Coconut source)
    def __hash__(self):  #639 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #639 (line in Coconut source)
    if not TYPE_CHECKING:  #639 (line in Coconut source)
        routes: T.Any  #639 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #639 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #639 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #639 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #639 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #639 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (routes,) = _coconut.data_field_getters(1)  #639 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #639 (line in Coconut source)

    def named(self) -> T.Dict[str, Api[T.Any, T.Any]]:  #658 (line in Coconut source)
        """The routes, by name, in the order that they were written in."""  #659 (line in Coconut source)
        return {name: x for name, x in vars(self.routes).items() if (isinstance)(x, Api)}  #660 (line in Coconut source)


# Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('routes',))  #660 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #666 (line in Coconut source)
if TYPE_CHECKING:  #666 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.Tuple['StdMethod', 'int', 'T.Any', 'T.Type[Accept]', 'TypeForm[_coconut_typevar_A_30]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #666 (line in Coconut source)
        __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #666 (line in Coconut source)
        def __new__(cls,  #666 (line in Coconut source)
            method: 'StdMethod',  #667 (line in Coconut source)
            status: 'int',  #668 (line in Coconut source)
            framing: 'T.Any',  #669 (line in Coconut source)
            contentType: 'T.Type[Accept]',  #670 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_30]'):  #671 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def method(self) -> 'StdMethod':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def status(self) -> 'int':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def framing(self) -> 'T.Any':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
        @_coconut.property  #666 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_30]':  #666 (line in Coconut source)
            raise _coconut.NotImplementedError()  #666 (line in Coconut source)
else:  #666 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.NamedTuple("StreamOf", [("method", 'StdMethod'), ("status", 'int'), ("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("result", 'TypeForm[_coconut_typevar_A_30]')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #666 (line in Coconut source)
        __slots__ = ()  #666 (line in Coconut source)
class StreamOf(_coconut_data_fields_StreamOf[_coconut_typevar_A_30],  #666 (line in Coconut source)
    Endpoint[ConduitT[T.Any, _coconut_typevar_A_30, T.Any]], _coconut.typing.Generic[_coconut_typevar_A_30]):  #672 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    """  #675 (line in Coconut source)


    __slots__ = ()  #666 (line in Coconut source)
    _coconut_is_data = True  #666 (line in Coconut source)
    __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #666 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #666 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #666 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #666 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #666 (line in Coconut source)
    def __eq__(self, other):  #666 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #666 (line in Coconut source)
    def __hash__(self):  #666 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #666 (line in Coconut source)
    if not TYPE_CHECKING:  #666 (line in Coconut source)
        method: StdMethod  #666 (line in Coconut source)
        status: int  #666 (line in Coconut source)
        framing: T.Any  #666 (line in Coconut source)
        contentType: T.Type[Accept]  #666 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_30]  #666 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #666 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #666 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #666 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #666 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #666 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, framing, contentType, result,) = _coconut.data_field_getters(5)  #666 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #666 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'framing', 'contentType', 'result'))  #666 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #678 (line in Coconut source)

def Stream(  #678 (line in Coconut source)
    method: StdMethod,  #679 (line in Coconut source)
    status: int,  #680 (line in Coconut source)
    framing: T.Any,  #681 (line in Coconut source)
    contentType: T.Type[Accept],  #682 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_31]  #683 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_31]:  #684 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    -- values that are sent as they're made, by a conduit (or from any iterable):
    --  see Servant.API.Stream
    """  #689 (line in Coconut source)
    return StreamOf(method, status, framing, contentType, tp)  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Stream)  #678 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #693 (line in Coconut source)

def StreamGet(  #693 (line in Coconut source)
    framing: T.Any,  #694 (line in Coconut source)
    contentType: T.Type[Accept],  #695 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_32]  #696 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_32]:  #697 (line in Coconut source)
    """
    type StreamGet = Stream 'GET 200
    -- StreamGet(NewlineFraming, JSON, User)
    """  #701 (line in Coconut source)
    return StreamOf(GET(), 200, framing, contentType, tp)  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamGet)  #693 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #705 (line in Coconut source)

def StreamPost(  #705 (line in Coconut source)
    framing: T.Any,  #706 (line in Coconut source)
    contentType: T.Type[Accept],  #707 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_33]  #708 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_33]:  #709 (line in Coconut source)
    """
    type StreamPost = Stream 'POST 200
    """  #712 (line in Coconut source)
    return StreamOf(POST(), 200, framing, contentType, tp)  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamPost)  #705 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #716 (line in Coconut source)
if TYPE_CHECKING:  #716 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.Tuple['T.Any', 'T.Type[Accept]', 'T.Type[_coconut_typevar_A_34]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34]):  #716 (line in Coconut source)
        __match_args__ = ('framing', 'contentType', 'bodyType')  #716 (line in Coconut source)
        def __new__(cls,  #716 (line in Coconut source)
            framing: 'T.Any',  #717 (line in Coconut source)
            contentType: 'T.Type[Accept]',  #718 (line in Coconut source)
            bodyType: 'T.Type[_coconut_typevar_A_34]'):  #719 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #716 (line in Coconut source)
        @_coconut.property  #716 (line in Coconut source)
        def framing(self) -> 'T.Any':  #716 (line in Coconut source)
            raise _coconut.NotImplementedError()  #716 (line in Coconut source)
        @_coconut.property  #716 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #716 (line in Coconut source)
            raise _coconut.NotImplementedError()  #716 (line in Coconut source)
        @_coconut.property  #716 (line in Coconut source)
        def bodyType(self) -> 'T.Type[_coconut_typevar_A_34]':  #716 (line in Coconut source)
            raise _coconut.NotImplementedError()  #716 (line in Coconut source)
else:  #716 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.NamedTuple("StreamBody", [("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("bodyType", 'T.Type[_coconut_typevar_A_34]')]), _coconut.typing.Generic[_coconut_typevar_A_34]):  #716 (line in Coconut source)
        __slots__ = ()  #716 (line in Coconut source)
class StreamBody(_coconut_data_fields_StreamBody[_coconut_typevar_A_34],  #716 (line in Coconut source)
    Combinator[  #720 (line in Coconut source)
    T.Tuple[ConduitT[T.Any, _coconut_typevar_A_34, T.Any]], T.Tuple[ConduitT[T.Any, _coconut_typevar_A_34, T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_34]):  #721 (line in Coconut source)
    """
    data StreamBody' (mods :: [Type]) (framing :: Type) (contentType :: Type) (a :: Type)
    -- a body that's read as it arrives, which is a conduit
    """  #726 (line in Coconut source)


# What there is in an API:


    __slots__ = ()  #716 (line in Coconut source)
    _coconut_is_data = True  #716 (line in Coconut source)
    __match_args__ = ('framing', 'contentType', 'bodyType')  #716 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #716 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #716 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #716 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #716 (line in Coconut source)
    def __eq__(self, other):  #716 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #716 (line in Coconut source)
    def __hash__(self):  #716 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #716 (line in Coconut source)
    if not TYPE_CHECKING:  #716 (line in Coconut source)
        framing: T.Any  #716 (line in Coconut source)
        contentType: T.Type[Accept]  #716 (line in Coconut source)
        bodyType: T.Type[_coconut_typevar_A_34]  #716 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #716 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #716 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #716 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #716 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #716 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (framing, contentType, bodyType,) = _coconut.data_field_getters(3)  #716 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #716 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('framing', 'contentType', 'bodyType'))  #716 (line in Coconut source)

class Route(_coconut.typing.NamedTuple("Route", [("parts", 'T.Tuple[T.Any, ...]'), ("endpoint", 'Api[T.Any, T.Any]'), ("handle", '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]')])):  #732 (line in Coconut source)
    """
    One way through an API: what there is along it, what's at the end, and how
    to find what handles it in the API's server, given all of its arguments.
    """  #740 (line in Coconut source)


    __slots__ = ()  #732 (line in Coconut source)
    _coconut_is_data = True  #732 (line in Coconut source)
    __match_args__ = ('parts', 'endpoint', 'handle')  #732 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #732 (line in Coconut source)
    def __eq__(self, other):  #732 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #732 (line in Coconut source)
    def __hash__(self):  #732 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #732 (line in Coconut source)
    if not TYPE_CHECKING:  #732 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #732 (line in Coconut source)
        endpoint: Api[T.Any, T.Any]  #732 (line in Coconut source)
        handle: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]  #732 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #732 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #732 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #732 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #732 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #732 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, endpoint, handle,) = _coconut.data_field_getters(3)  #732 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #732 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'endpoint', 'handle'))  #732 (line in Coconut source)

def countArgs(parts: T.Tuple[T.Any, ...], kind: str) -> int:  #743 (line in Coconut source)
    """
    How many arguments some parts have, of a kind that's "serverArgs",
    "clientArgs", or "linkArgs".
    """  #747 (line in Coconut source)
    return sum((0 if (isinstance)(part, str) else getattr(part, kind) for part in parts))  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countArgs)  #743 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def _through(route: Route, choose: _coconut.typing.Callable[[T.Any], T.Any]) -> Route:  #751 (line in Coconut source)
    """A route of one of an API's parts, whose server is chosen from the whole one."""  #752 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(handle=lambda server, args: route.handle(choose(server), args))  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #751 (line in Coconut source)


@_coconut_tco  #756 (line in Coconut source)
def _after_parts(parts: T.Tuple[T.Any, ...], n: int, route: Route) -> Route:  #756 (line in Coconut source)
    """A route that has n arguments before it, for some parts, which its server is a function of."""  #757 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(  #758 (line in Coconut source)
        parts=(*parts, *route.parts),  #759 (line in Coconut source)
        handle=lambda server, args: route.handle(  #760 (line in Coconut source)
            server(*args[:n]) if n else server, args[n:]))  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_parts)  #756 (line in Coconut source)


if TYPE_CHECKING:  #766 (line in Coconut source)
    def routesOf(api: Api[T.Any, T.Any]) -> T.List[Route]:  #766 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #766 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #774 (line in Coconut source)
            apis = api.apis  #773 (line in Coconut source)
            return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #774 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #776 (line in Coconut source)
            _coconut_case_api_0 = api  #776 (line in Coconut source)
            return [  #777 (line in Coconut source)
                _through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #778 (line in Coconut source)
                for name, inner in _coconut_case_api_0.named().items()  #779 (line in Coconut source)
                for route in routesOf(inner)]  #780 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #782 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_0) and _coconut.bool():  #782 (line in Coconut source)
            _coconut_case_parts_0 = api.path  #783 (line in Coconut source)
            _coconut_case_end_0 = api.api  #783 (line in Coconut source)
            return [Route(_coconut_case_parts_0, _coconut_case_end_0, lambda server, args: server(*args)),]  #783 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #785 (line in Coconut source)
            _coconut_case_api_1 = _coconut_sentinel  #785 (line in Coconut source)
            _coconut_case_parts_1 = api.path  #786 (line in Coconut source)
            return [_after_parts(_coconut_case_parts_1, countArgs(_coconut_case_parts_1, "serverArgs"), route)  #786 (line in Coconut source)
                for route in routesOf(_coconut_case_api_1)]  #787 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #789 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_1):  #789 (line in Coconut source)
            _coconut_case_end_1 = api  #789 (line in Coconut source)
            return [Route((), _coconut_case_end_1, lambda server, _: server()),]  #789 (line in Coconut source)
        if _coconut.isinstance(api, EmptyAPI):  #790 (line in Coconut source)
            return []  #790 (line in Coconut source)
        _coconut_case_end_2 = api  #791 (line in Coconut source)
        return [Route((), _coconut_case_end_2, lambda server, _: server),]  #791 (line in Coconut source)


else:  #766 (line in Coconut source)
    @_coconut_match_params('0 api', {"api": 'Api[T.Any, T.Any]', "return": 'T.List[Route]'})  #766 (line in Coconut source)
    def routesOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #766 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #766 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #766 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #766 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #766 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #766 (line in Coconut source)
        if not _coconut_match_check_3:  #773 (line in Coconut source)
            if _coconut_match_args_len == 1:  #773 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #773 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Several):  #773 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Several, 'Several', 1)  #773 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #773 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_10[0]  #773 (line in Coconut source)
                        if not _coconut_match_kwargs:  #773 (line in Coconut source)
                            _coconut_match_check_3 = True  #773 (line in Coconut source)
            if _coconut_match_check_3:  #773 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #773 (line in Coconut source)

                return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #774 (line in Coconut source)

        if not _coconut_match_check_3:  #776 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #776 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)):  #776 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #776 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, NamedRoutes):  #776 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_11  #776 (line in Coconut source)
                    if not _coconut_match_kwargs:  #776 (line in Coconut source)
                        _coconut_match_check_3 = True  #776 (line in Coconut source)
            if _coconut_match_check_3:  #776 (line in Coconut source)
                api = _coconut_match_set_name_api  #776 (line in Coconut source)

                return [_through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #778 (line in Coconut source)
                    for name, inner in api.named().items()  #779 (line in Coconut source)
                    for route in routesOf(inner)]  #780 (line in Coconut source)

        if not _coconut_match_check_3:  #782 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #782 (line in Coconut source)
            if _coconut_match_args_len == 1:  #782 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #782 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Under):  #782 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Under, 'Under', 2)  #782 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #782 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_13[0]  #782 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_13[1], Endpoint):  #782 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_13[1]  #782 (line in Coconut source)
                            if not _coconut_match_kwargs:  #782 (line in Coconut source)
                                _coconut_match_check_3 = True  #782 (line in Coconut source)
            if _coconut_match_check_3:  #782 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #782 (line in Coconut source)
                end = _coconut_match_set_name_end  #782 (line in Coconut source)

                return [Route(parts, end, lambda server, args: server(*args)),]  #783 (line in Coconut source)

        if not _coconut_match_check_3:  #785 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #785 (line in Coconut source)
            if _coconut_match_args_len == 1:  #785 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #785 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Under):  #785 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Under, 'Under', 2)  #785 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #785 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_15[0]  #785 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_15[1]  #785 (line in Coconut source)
                        if not _coconut_match_kwargs:  #785 (line in Coconut source)
                            _coconut_match_check_3 = True  #785 (line in Coconut source)
            if _coconut_match_check_3:  #785 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #785 (line in Coconut source)
                api = _coconut_match_set_name_api  #785 (line in Coconut source)

                return [_after_parts(parts, countArgs(parts, "serverArgs"), route)  #786 (line in Coconut source)
                    for route in routesOf(api)]  #787 (line in Coconut source)

        if not _coconut_match_check_3:  #789 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #789 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #789 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #789 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Endpoint):  #789 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_16  #789 (line in Coconut source)
                    if not _coconut_match_kwargs:  #789 (line in Coconut source)
                        _coconut_match_check_3 = True  #789 (line in Coconut source)
            if _coconut_match_check_3:  #789 (line in Coconut source)
                end = _coconut_match_set_name_end  #789 (line in Coconut source)

                return [Route((), end, lambda server, _: server()),]  #789 (line in Coconut source)

        if not _coconut_match_check_3:  #790 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #790 (line in Coconut source)
            if _coconut_match_args_len == 1:  #790 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #790 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, EmptyAPI):  #790 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, EmptyAPI, 'EmptyAPI', 0)  #790 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #790 (line in Coconut source)
                        if not _coconut_match_kwargs:  #790 (line in Coconut source)
                            _coconut_match_check_3 = True  #790 (line in Coconut source)
            if _coconut_match_check_3:  #790 (line in Coconut source)

                return []  #790 (line in Coconut source)

        if not _coconut_match_check_3:  #791 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #791 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #791 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #791 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_19  #791 (line in Coconut source)
                if not _coconut_match_kwargs:  #791 (line in Coconut source)
                    _coconut_match_check_3 = True  #791 (line in Coconut source)
            if _coconut_match_check_3:  #791 (line in Coconut source)
                end = _coconut_match_set_name_end  #791 (line in Coconut source)

                return [Route((), end, lambda server, _: server),]  #791 (line in Coconut source)



        if _coconut_match_check_3 is False:  #766 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def routesOf', _coconut_match_args, _coconut_match_kwargs)  #766 (line in Coconut source)




if TYPE_CHECKING:  #794 (line in Coconut source)
    @_coconut_tco  #794 (line in Coconut source)
    def eachRoute(api: Api[T.Any, T.Any], state: T.Any, kind: str, always: bool, supply: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any], finish: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #794 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #794 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #809 (line in Coconut source)
            apis = api.apis  #809 (line in Coconut source)
            return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #810 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #812 (line in Coconut source)
            _coconut_case_api_2 = api  #818 (line in Coconut source)
            return _types.SimpleNamespace(**{  #818 (line in Coconut source)
                name: eachRoute(inner, state, kind, always, supply, finish)  #819 (line in Coconut source)
                for name, inner in _coconut_case_api_2.named().items()})  #820 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #822 (line in Coconut source)
            parts = api.path  #822 (line in Coconut source)
            _coconut_case_api_3 = api.api  #822 (line in Coconut source)
            ends = (isinstance)(_coconut_case_api_3, Endpoint)  #823 (line in Coconut source)
            after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #824 (line in Coconut source)
            rest = lambda args: finish(_coconut_case_api_3, after(args)) if ends else eachRoute(  #825 (line in Coconut source)
                _coconut_case_api_3, after(args), kind, always, supply, finish)  #826 (line in Coconut source)
            return (  #828 (line in Coconut source)
                (lambda *args: rest(args))  #829 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always)  #830 (line in Coconut source)
                else rest(()))  #831 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #833 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_2):  #834 (line in Coconut source)
            _coconut_case_end_3 = api  #834 (line in Coconut source)
            return ((lambda: finish(_coconut_case_end_3, state)) if always else finish(_coconut_case_end_3, state))  #834 (line in Coconut source)
        _coconut_case_end_4 = api  #836 (line in Coconut source)
        return finish(_coconut_case_end_4, state)  #836 (line in Coconut source)


else:  #794 (line in Coconut source)
    @_coconut_tco  #794 (line in Coconut source)
    @_coconut_match_params('0 api, state, kind, always, supply, finish', {"api": 'Api[T.Any, T.Any]', "state": 'T.Any', "kind": 'str', "always": 'bool', "supply": '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any]', "finish": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "return": 'T.Any'})  #794 (line in Coconut source)
    def eachRoute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #794 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #794 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #794 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #794 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #794 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #794 (line in Coconut source)
        if not _coconut_match_check_4:  #809 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #809 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #809 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #809 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #809 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #809 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #809 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #809 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #809 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Several):  #809 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_20, Several, 'Several', 1)  #809 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_21  #809 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_22  #809 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_23  #809 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_24  #809 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_25  #809 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #809 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_26[0]  #809 (line in Coconut source)
                        if not _coconut_match_kwargs:  #809 (line in Coconut source)
                            _coconut_match_check_4 = True  #809 (line in Coconut source)
            if _coconut_match_check_4:  #809 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #809 (line in Coconut source)
                state = _coconut_match_set_name_state  #809 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #809 (line in Coconut source)
                always = _coconut_match_set_name_always  #809 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #809 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #809 (line in Coconut source)

                return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #810 (line in Coconut source)

        if not _coconut_match_check_4:  #811 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #811 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #811 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #811 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #811 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #811 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #811 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #811 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #811 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, NamedRoutes):  #811 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_27  #811 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_28  #811 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_29  #811 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_30  #811 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_31  #811 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_32  #811 (line in Coconut source)
                    if not _coconut_match_kwargs:  #811 (line in Coconut source)
                        _coconut_match_check_4 = True  #811 (line in Coconut source)
            if _coconut_match_check_4:  #811 (line in Coconut source)
                api = _coconut_match_set_name_api  #811 (line in Coconut source)
                state = _coconut_match_set_name_state  #811 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #811 (line in Coconut source)
                always = _coconut_match_set_name_always  #811 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #811 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #811 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #818 (line in Coconut source)
                    name: eachRoute(inner, state, kind, always, supply, finish)  #819 (line in Coconut source)
                    for name, inner in api.named().items()})  #820 (line in Coconut source)

        if not _coconut_match_check_4:  #822 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #822 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #822 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #822 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #822 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #822 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #822 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #822 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #822 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Under):  #822 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_33, Under, 'Under', 2)  #822 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_34  #822 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_35  #822 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_36  #822 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_37  #822 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_38  #822 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #822 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_39[0]  #822 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_39[1]  #822 (line in Coconut source)
                        if not _coconut_match_kwargs:  #822 (line in Coconut source)
                            _coconut_match_check_4 = True  #822 (line in Coconut source)
            if _coconut_match_check_4:  #822 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #822 (line in Coconut source)
                api = _coconut_match_set_name_api  #822 (line in Coconut source)
                state = _coconut_match_set_name_state  #822 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #822 (line in Coconut source)
                always = _coconut_match_set_name_always  #822 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #822 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #822 (line in Coconut source)

                ends = (isinstance)(api, Endpoint)  #823 (line in Coconut source)
                after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #824 (line in Coconut source)
                rest = lambda args: finish(api, after(args)) if ends else eachRoute(  #825 (line in Coconut source)
                    api, after(args), kind, always, supply, finish)  #826 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always):  #830 (line in Coconut source)
                    return (lambda *args: rest(args))  #829 (line in Coconut source)
                return _coconut_tail_call_of(rest)(())  #831 (line in Coconut source)

        if not _coconut_match_check_4:  #833 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #833 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ("always" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #833 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #833 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #833 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #833 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_args[3]  #833 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #833 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_40  #833 (line in Coconut source)
                    if not _coconut_match_kwargs:  #833 (line in Coconut source)
                        _coconut_match_check_4 = True  #833 (line in Coconut source)
            if _coconut_match_check_4:  #833 (line in Coconut source)
                end = _coconut_match_set_name_end  #833 (line in Coconut source)
                state = _coconut_match_set_name_state  #833 (line in Coconut source)
                always = _coconut_match_set_name_always  #833 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #833 (line in Coconut source)

                if always:  #834 (line in Coconut source)
                    return (lambda: finish(end, state))  #834 (line in Coconut source)
                return _coconut_tail_call_of(finish)(end, state)  #834 (line in Coconut source)

        if not _coconut_match_check_4:  #836 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #836 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #836 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #836 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #836 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #836 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_match_temp_41  #836 (line in Coconut source)
                if not _coconut_match_kwargs:  #836 (line in Coconut source)
                    _coconut_match_check_4 = True  #836 (line in Coconut source)
            if _coconut_match_check_4:  #836 (line in Coconut source)
                end = _coconut_match_set_name_end  #836 (line in Coconut source)
                state = _coconut_match_set_name_state  #836 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #836 (line in Coconut source)

                return _coconut_tail_call_of(finish)(end, state)  #836 (line in Coconut source)



        if _coconut_match_check_4 is False:  #794 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eachRoute', _coconut_match_args, _coconut_match_kwargs)  #794 (line in Coconut source)




if TYPE_CHECKING:  #839 (line in Coconut source)
    @_coconut_tco  #839 (line in Coconut source)
    def hoistRoutes(api: Api[T.Any, T.Any], kind: str, nat: _coconut.typing.Callable[[T.Any], T.Any], handlers: T.Any) -> T.Any:  #839 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #839 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #850 (line in Coconut source)
            apis = api.apis  #850 (line in Coconut source)
            return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #851 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #852 (line in Coconut source)
            _coconut_case_api_4 = api  #852 (line in Coconut source)
            return _types.SimpleNamespace(**{  #852 (line in Coconut source)
                name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #853 (line in Coconut source)
                for name, inner in _coconut_case_api_4.named().items()})  #854 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #856 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_3) and _coconut.bool():  #857 (line in Coconut source)
            _coconut_case_handler_0 = handlers  #861 (line in Coconut source)
            return lambda *args: nat(_coconut_case_handler_0(*args))  #861 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #862 (line in Coconut source)
            _coconut_case_api_5 = _coconut_sentinel  #862 (line in Coconut source)
            parts = api.path  #862 (line in Coconut source)
            go = _coconut_partial(hoistRoutes, _coconut_case_api_5, kind, nat)  #863 (line in Coconut source)
            return (lambda *args: go(handlers(*args))) if countArgs(parts, kind) else go(handlers)  #864 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #865 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_4):  #865 (line in Coconut source)
            _coconut_case_handler_1 = handlers  #865 (line in Coconut source)
            return lambda: nat(_coconut_case_handler_1())  #865 (line in Coconut source)
        _coconut_case_item_0 = api  #866 (line in Coconut source)
        if kind == "clientArgs" and _coconut.bool():  #866 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Raw)  #866 (line in Coconut source)
            _coconut_case_handler_2 = handlers  #866 (line in Coconut source)
            return lambda method: nat(_coconut_case_handler_2(method))  #866 (line in Coconut source)
        _coconut_case_handler_3 = handlers  #867 (line in Coconut source)
        return _coconut_case_handler_3  #867 (line in Coconut source)


else:  #839 (line in Coconut source)
    @_coconut_tco  #839 (line in Coconut source)
    @_coconut_match_params('0 api, kind, nat, handlers', {"api": 'Api[T.Any, T.Any]', "kind": 'str', "nat": '_coconut.typing.Callable[[T.Any], T.Any]', "handlers": 'T.Any', "return": 'T.Any'})  #839 (line in Coconut source)
    def hoistRoutes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #839 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #839 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #839 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #839 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #839 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #839 (line in Coconut source)
        if not _coconut_match_check_5:  #850 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #850 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #850 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #850 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #850 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #850 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #850 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Several):  #850 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_42, Several, 'Several', 1)  #850 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_43  #850 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_44  #850 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_45  #850 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #850 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_46[0]  #850 (line in Coconut source)
                        if not _coconut_match_kwargs:  #850 (line in Coconut source)
                            _coconut_match_check_5 = True  #850 (line in Coconut source)
            if _coconut_match_check_5:  #850 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #850 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #850 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #850 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #850 (line in Coconut source)

                return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #851 (line in Coconut source)

        if not _coconut_match_check_5:  #852 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #852 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #852 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #852 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #852 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #852 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #852 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, NamedRoutes):  #852 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_47  #852 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_48  #852 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_49  #852 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_50  #852 (line in Coconut source)
                    if not _coconut_match_kwargs:  #852 (line in Coconut source)
                        _coconut_match_check_5 = True  #852 (line in Coconut source)
            if _coconut_match_check_5:  #852 (line in Coconut source)
                api = _coconut_match_set_name_api  #852 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #852 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #852 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #852 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #852 (line in Coconut source)
                    name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #853 (line in Coconut source)
                    for name, inner in api.named().items()})  #854 (line in Coconut source)

        if not _coconut_match_check_5:  #856 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #856 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #856 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #856 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #856 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #856 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Under):  #856 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_51, Under, 'Under', 2)  #856 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_52  #856 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_53  #856 (line in Coconut source)
                    if (_coconut_match_temp_54 is not None) and (  #856 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_54[1], Endpoint)):  #857 (line in Coconut source)
                        if not _coconut_match_kwargs:  #856 (line in Coconut source)
                            _coconut_match_check_5 = True  #856 (line in Coconut source)
            if _coconut_match_check_5:  #856 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #856 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #856 (line in Coconut source)

                return lambda *args: nat(handler(*args))  #861 (line in Coconut source)

        if not _coconut_match_check_5:  #862 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #862 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #862 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #862 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #862 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #862 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #862 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Under):  #862 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_55, Under, 'Under', 2)  #862 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_56  #862 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_57  #862 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_58  #862 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #862 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_59[0]  #862 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_59[1]  #862 (line in Coconut source)
                        if not _coconut_match_kwargs:  #862 (line in Coconut source)
                            _coconut_match_check_5 = True  #862 (line in Coconut source)
            if _coconut_match_check_5:  #862 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #862 (line in Coconut source)
                api = _coconut_match_set_name_api  #862 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #862 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #862 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #862 (line in Coconut source)

                go = _coconut_partial(hoistRoutes, api, kind, nat)  #863 (line in Coconut source)
                if countArgs(parts, kind):  #864 (line in Coconut source)
                    return (lambda *args: go(handlers(*args)))  #864 (line in Coconut source)
                return _coconut_tail_call_of(go)(handlers)  #864 (line in Coconut source)

        if not _coconut_match_check_5:  #865 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #865 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #865 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #865 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #865 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #865 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_60  #865 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_61  #865 (line in Coconut source)
                    if not _coconut_match_kwargs:  #865 (line in Coconut source)
                        _coconut_match_check_5 = True  #865 (line in Coconut source)
            if _coconut_match_check_5:  #865 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #865 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #865 (line in Coconut source)

                return lambda: nat(handler())  #865 (line in Coconut source)

        if not _coconut_match_check_5:  #866 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #866 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #866 (line in Coconut source)
                if _coconut_match_args[1] == "clientArgs":  #866 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #866 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #866 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #866 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Raw):  #866 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_62, Raw, 'Raw', 0)  #866 (line in Coconut source)
                        _coconut_match_set_name_nat = _coconut_match_temp_63  #866 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_64  #866 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #866 (line in Coconut source)
                            if not _coconut_match_kwargs:  #866 (line in Coconut source)
                                _coconut_match_check_5 = True  #866 (line in Coconut source)
            if _coconut_match_check_5:  #866 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #866 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #866 (line in Coconut source)

                return lambda method: nat(handler(method))  #866 (line in Coconut source)

        if not _coconut_match_check_5:  #867 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #867 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #867 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #867 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_66  #867 (line in Coconut source)
                if not _coconut_match_kwargs:  #867 (line in Coconut source)
                    _coconut_match_check_5 = True  #867 (line in Coconut source)
            if _coconut_match_check_5:  #867 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #867 (line in Coconut source)

                return handler  #867 (line in Coconut source)



        if _coconut_match_check_5 is False:  #839 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hoistRoutes', _coconut_match_args, _coconut_match_kwargs)  #839 (line in Coconut source)




def _checked(  #870 (line in Coconut source)
    parts: T.Tuple[T.Any, ...],  #871 (line in Coconut source)
    kind: str,  #872 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #873 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #874 (line in Coconut source)
    wants = [part for part in parts if countArgs((part,), kind)]  #875 (line in Coconut source)
    if len(args) != len(wants):  #876 (line in Coconut source)
        raise TypeError(  #877 (line in Coconut source)
            f"this route takes {len(wants)} arguments ({', '.join(map(repr, wants))}), but {len(args)} were given")  #878 (line in Coconut source)
    return args  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #870 (line in Coconut source)


if TYPE_CHECKING:  #883 (line in Coconut source)
    @_coconut_tco  #883 (line in Coconut source)
    def _after(parts: T.Any, args: T.Any, state: T.Any, kind: str, supply: T.Any) -> T.Any:  #883 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #883 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #886 (line in Coconut source)
            return state  #886 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) >= 1:  #887 (line in Coconut source)
            part = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #887 (line in Coconut source)
            rest = _coconut.tuple(parts)[1:]  #887 (line in Coconut source)
            n = countArgs((part,), kind)  #888 (line in Coconut source)
            return _after(rest, args[n:], supply(part, args[:n], state), kind, supply)  #889 (line in Coconut source)


        raise _coconut.NotImplementedError  #883 (line in Coconut source)
else:  #883 (line in Coconut source)
    @_coconut_tco  #883 (line in Coconut source)
    @_coconut_match_params('1 parts, args, state, kind, supply', {"parts": 'T.Any', "args": 'T.Any', "state": 'T.Any', "kind": 'str', "supply": 'T.Any', "return": 'T.Any'})  #883 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #883 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #883 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #883 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #883 (line in Coconut source)
        while True:  #883 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #883 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #883 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #883 (line in Coconut source)
            if not _coconut_match_check_6:  #886 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("state" not in _coconut_match_kwargs):  #886 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #886 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[2]  #886 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 0):  #886 (line in Coconut source)
                        if not _coconut_match_kwargs:  #886 (line in Coconut source)
                            _coconut_match_check_6 = True  #886 (line in Coconut source)
                if _coconut_match_check_6:  #886 (line in Coconut source)
                    state = _coconut_match_set_name_state  #886 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #886 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #886 (line in Coconut source)

                    return state  #886 (line in Coconut source)

            if not _coconut_match_check_6:  #887 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)):  #887 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #887 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #887 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #887 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("kind")  #887 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #887 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) >= 1):  #887 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_68[0]  #887 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_69  #887 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_70  #887 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_71  #887 (line in Coconut source)
                        _coconut_match_set_name_supply = _coconut_match_temp_72  #887 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut.tuple(_coconut_match_temp_68)[1:]  #887 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_73  #887 (line in Coconut source)
                        if not _coconut_match_kwargs:  #887 (line in Coconut source)
                            _coconut_match_check_6 = True  #887 (line in Coconut source)
                if _coconut_match_check_6:  #887 (line in Coconut source)
                    part = _coconut_match_set_name_part  #887 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #887 (line in Coconut source)
                    args = _coconut_match_set_name_args  #887 (line in Coconut source)
                    state = _coconut_match_set_name_state  #887 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #887 (line in Coconut source)
                    supply = _coconut_match_set_name_supply  #887 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #887 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #887 (line in Coconut source)

                    n = countArgs((part,), kind)  #888 (line in Coconut source)
                    try:  #889 (line in Coconut source)
                        _coconut_tre_check_0 = _after is _coconut_recursive_func_0  #889 (line in Coconut source)
                    except _coconut.NameError:  #889 (line in Coconut source)
                        _coconut_tre_check_0 = False  #889 (line in Coconut source)
                    if _coconut_tre_check_0:  #889 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(rest, args[n:], supply(part, args[:n], state), kind, supply)  #889 (line in Coconut source)
                        continue  #889 (line in Coconut source)
                    else:  #889 (line in Coconut source)
                        return _coconut_tail_call_of(_after)(rest, args[n:], supply(part, args[:n], state), kind, supply)  #889 (line in Coconut source)




            if _coconut_match_check_6 is False:  #883 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs)  #883 (line in Coconut source)
            return None  #883 (line in Coconut source)

    _coconut_recursive_func_0 = _after  #883 (line in Coconut source)



__all__ = [  #892 (line in Coconut source)
    "Api",  #893 (line in Coconut source)
    "Endpoint",  #894 (line in Coconut source)
    "Several",  #895 (line in Coconut source)
    "Under",  #896 (line in Coconut source)
    "Combinator",  #897 (line in Coconut source)
    "Steps",  #898 (line in Coconut source)
    "CaptureOf",  #899 (line in Coconut source)
    "Capture",  #900 (line in Coconut source)
    "Capture_",  #901 (line in Coconut source)
    "CaptureAll",  #902 (line in Coconut source)
    "QueryParamOf",  #903 (line in Coconut source)
    "QueryParam",  #904 (line in Coconut source)
    "QueryParam_",  #905 (line in Coconut source)
    "QueryParams",  #906 (line in Coconut source)
    "QueryFlag",  #907 (line in Coconut source)
    "QueryString",  #908 (line in Coconut source)
    "HeaderOf",  #909 (line in Coconut source)
    "Header",  #910 (line in Coconut source)
    "Header_",  #911 (line in Coconut source)
    "Host",  #912 (line in Coconut source)
    "ReqBodyOf",  #913 (line in Coconut source)
    "ReqBody",  #914 (line in Coconut source)
    "ReqBody_",  #915 (line in Coconut source)
    "RemoteHost",  #916 (line in Coconut source)
    "IsSecure",  #917 (line in Coconut source)
    "HttpVersion",  #918 (line in Coconut source)
    "Vault",  #919 (line in Coconut source)
    "WithResource",  #920 (line in Coconut source)
    "Summary",  #921 (line in Coconut source)
    "Description",  #922 (line in Coconut source)
    "OperationId",  #923 (line in Coconut source)
    "Fragment",  #924 (line in Coconut source)
    "WithNamedContext",  #925 (line in Coconut source)
    "BasicAuthData",  #926 (line in Coconut source)
    "BasicAuth",  #927 (line in Coconut source)
    "AuthenticatedRequest",  #928 (line in Coconut source)
    "AuthProtect",  #929 (line in Coconut source)
    "Verb",  #930 (line in Coconut source)
    "VerbOf",  #931 (line in Coconut source)
    "Get",  #932 (line in Coconut source)
    "Post",  #933 (line in Coconut source)
    "Put",  #934 (line in Coconut source)
    "Delete",  #935 (line in Coconut source)
    "Patch",  #936 (line in Coconut source)
    "PostCreated",  #937 (line in Coconut source)
    "PutCreated",  #938 (line in Coconut source)
    "GetAccepted",  #939 (line in Coconut source)
    "PostAccepted",  #940 (line in Coconut source)
    "DeleteAccepted",  #941 (line in Coconut source)
    "PatchAccepted",  #942 (line in Coconut source)
    "PutAccepted",  #943 (line in Coconut source)
    "GetNonAuthoritative",  #944 (line in Coconut source)
    "PostNonAuthoritative",  #945 (line in Coconut source)
    "DeleteNonAuthoritative",  #946 (line in Coconut source)
    "PatchNonAuthoritative",  #947 (line in Coconut source)
    "PutNonAuthoritative",  #948 (line in Coconut source)
    "GetResetContent",  #949 (line in Coconut source)
    "PostResetContent",  #950 (line in Coconut source)
    "GetPartialContent",  #951 (line in Coconut source)
    "NoContentVerb",  #952 (line in Coconut source)
    "GetNoContent",  #953 (line in Coconut source)
    "PostNoContent",  #954 (line in Coconut source)
    "DeleteNoContent",  #955 (line in Coconut source)
    "PatchNoContent",  #956 (line in Coconut source)
    "PutNoContent",  #957 (line in Coconut source)
    "WithStatus",  #958 (line in Coconut source)
    "UVerb",  #959 (line in Coconut source)
    "Raw",  #960 (line in Coconut source)
    "EmptyAPI",  #961 (line in Coconut source)
    "NamedRoutes",  #962 (line in Coconut source)
    "StreamOf",  #963 (line in Coconut source)
    "Stream",  #964 (line in Coconut source)
    "StreamGet",  #965 (line in Coconut source)
    "StreamPost",  #966 (line in Coconut source)
    "StreamBody",  #967 (line in Coconut source)
    "Route",  #968 (line in Coconut source)
    "countArgs",  #969 (line in Coconut source)
    "routesOf",  #970 (line in Coconut source)
    "eachRoute",  #971 (line in Coconut source)
    "hoistRoutes"]  #972 (line in Coconut source)
