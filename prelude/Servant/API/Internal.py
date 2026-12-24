#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ec86076

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
_coconut_typevar_Ss_5 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_5")  #132 (line in Coconut source)
_coconut_typevar_Cs_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_4")  #132 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #132 (line in Coconut source)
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
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4]], _coconut_typevar_C_3], other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_2,]), _None]) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4], _coconut_typevar_A_2], _coconut_typevar_C_3]:  #129 (line in Coconut source)
        ...  #129 (line in Coconut source)


    @T.overload  #131 (line in Coconut source)
    def __truediv__(  #132 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4]]], other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_3,]), (_coconut.typing.Tuple[_coconut_typevar_B_0,])]  #133 (line in Coconut source)
        ) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5], _coconut_typevar_A_3], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4], _coconut_typevar_B_0]]:  #134 (line in Coconut source)
        ...  #132 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #136 (line in Coconut source)
        return (Under(_parts(self), other)  #138 (line in Coconut source)
            if (isinstance)(other, Api)  #139 (line in Coconut source)
            else Steps((*_parts(self), *_parts(other))))  #140 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #137 (line in Coconut source)

_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #144 (line in Coconut source)
if TYPE_CHECKING:  #144 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #144 (line in Coconut source)
        __match_args__ = ('parts',)  #144 (line in Coconut source)
        def __new__(cls, parts: 'T.Tuple[T.Any, ...]') -> 'Steps[_coconut.typing.Any, _coconut.typing.Any]':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
        @_coconut.property  #144 (line in Coconut source)
        def parts(self) -> 'T.Tuple[T.Any, ...]':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.NamedTuple("Steps", [("parts", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #144 (line in Coconut source)
        __slots__ = ()  #144 (line in Coconut source)
class Steps(_coconut_data_fields_Steps[_coconut_typevar_S_4, _coconut_typevar_C_4], Combinator[_coconut_typevar_S_4, _coconut_typevar_C_4], _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #144 (line in Coconut source)
    """Several parts of a route."""  #145 (line in Coconut source)


    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('parts',)  #144 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #144 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #144 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #144 (line in Coconut source)

if TYPE_CHECKING:  #148 (line in Coconut source)
    def _parts(path: T.Any) -> T.Tuple[T.Any, ...]:  #148 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #148 (line in Coconut source)

        if _coconut.isinstance(path, str):  #151 (line in Coconut source)
            _coconut_case_path_0 = path  #151 (line in Coconut source)
            return tuple((name for name in _coconut_case_path_0.split("/") if name))  #151 (line in Coconut source)
        if _coconut.isinstance(path, Steps):  #152 (line in Coconut source)
            parts = path.parts  #152 (line in Coconut source)
            return parts  #152 (line in Coconut source)
        return (path,)  #153 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_match_params('0 path', {"path": 'T.Any', "return": 'T.Tuple[T.Any, ...]'})  #148 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #148 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #151 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                path = _coconut_match_set_name_path  #151 (line in Coconut source)

                return tuple((name for name in path.split("/") if name))  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Steps):  #152 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_1, Steps, 'Steps', 1)  #152 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_2[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #152 (line in Coconut source)

                return parts  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #153 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_3  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                path = _coconut_match_set_name_path  #153 (line in Coconut source)

                return (path,)  #153 (line in Coconut source)



        if _coconut_match_check_0 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #156 (line in Coconut source)
if TYPE_CHECKING:  #156 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #156 (line in Coconut source)
        __match_args__ = ('mods', 'captureName', 'captureType')  #156 (line in Coconut source)
        def __new__(cls,  #156 (line in Coconut source)
            mods: 'Modifiers',  #157 (line in Coconut source)
            captureName: 'str',  #158 (line in Coconut source)
            captureType: 'T.Any') -> 'CaptureOf[_coconut.typing.Any, _coconut.typing.Any]':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def captureName(self) -> 'str':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def captureType(self) -> 'T.Any':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.NamedTuple("CaptureOf", [("mods", 'Modifiers'), ("captureName", 'str'), ("captureType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #156 (line in Coconut source)
        __slots__ = ()  #156 (line in Coconut source)
class CaptureOf(_coconut_data_fields_CaptureOf[_coconut_typevar_S_5, _coconut_typevar_C_5],  #156 (line in Coconut source)
    Combinator[_coconut_typevar_S_5, _coconut_typevar_C_5], _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #160 (line in Coconut source)
    """
    data Capture' mods sym a
    -- what a Capture is
    """  #164 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('mods', 'captureName', 'captureType')  #156 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        mods: Modifiers  #156 (line in Coconut source)
        captureName: str  #156 (line in Coconut source)
        captureType: T.Any  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, captureName, captureType,) = _coconut.data_field_getters(3)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    linkArgs = 1  #165 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'captureName', 'captureType'))  #165 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #168 (line in Coconut source)

def Capture(name: str, tp: TypeForm[_coconut_typevar_A_4]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_4,]), (_coconut.typing.Tuple[_coconut_typevar_A_4,])]:  #168 (line in Coconut source)
    """
    type Capture = Capture' '[] :: Symbol -> Type -> Type
    -- part of the path, by way of Web.HttpApiData: "users" / Capture("id", int)
    """  #172 (line in Coconut source)
    return CaptureOf([], name, tp)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture)  #168 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #176 (line in Coconut source)

@T.overload  #176 (line in Coconut source)
def Capture_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Strict], T.Type[Required], Description])], name: str, tp: TypeForm[_coconut_typevar_A_5]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_5,]), (_coconut.typing.Tuple[_coconut_typevar_A_5,])]:  # pyright: ignore[reportOverlappingOverload]  #177 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #176 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #178 (line in Coconut source)

@T.overload  #178 (line in Coconut source)
def Capture_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required], Description])], name: str, tp: TypeForm[_coconut_typevar_A_6]) -> CaptureOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_6],]), (_coconut.typing.Tuple[_coconut_typevar_A_6,])]:  #179 (line in Coconut source)
    ...  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #178 (line in Coconut source)


def Capture_(mods: Modifiers, name: str, tp: T.Any) -> T.Any:  #182 (line in Coconut source)
    """
    data Capture' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- Capture_([Lenient], "id", int) is an Either, for a handler that wants to
    --  know about the ones that can't be parsed (which no other route gets)
    """  #187 (line in Coconut source)
    return CaptureOf(mods, name, tp)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #182 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #191 (line in Coconut source)
if TYPE_CHECKING:  #191 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_7]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #191 (line in Coconut source)
        __match_args__ = ('captureName', 'captureType')  #191 (line in Coconut source)
        def __new__(cls,  #191 (line in Coconut source)
            captureName: 'str',  #192 (line in Coconut source)
            captureType: 'TypeForm[_coconut_typevar_A_7]'):  #193 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #191 (line in Coconut source)
        @_coconut.property  #191 (line in Coconut source)
        def captureName(self) -> 'str':  #191 (line in Coconut source)
            raise _coconut.NotImplementedError()  #191 (line in Coconut source)
        @_coconut.property  #191 (line in Coconut source)
        def captureType(self) -> 'TypeForm[_coconut_typevar_A_7]':  #191 (line in Coconut source)
            raise _coconut.NotImplementedError()  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.NamedTuple("CaptureAll", [("captureName", 'str'), ("captureType", 'TypeForm[_coconut_typevar_A_7]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #191 (line in Coconut source)
        __slots__ = ()  #191 (line in Coconut source)
class CaptureAll(_coconut_data_fields_CaptureAll[_coconut_typevar_A_7],  #191 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_7]], T.Tuple[T.Sequence[_coconut_typevar_A_7]]], _coconut.typing.Generic[_coconut_typevar_A_7]):  #194 (line in Coconut source)
    """
    data CaptureAll (sym :: Symbol) (a :: Type)
    -- all of the rest of the path
    """  #198 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('captureName', 'captureType')  #191 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #191 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #191 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        captureName: str  #191 (line in Coconut source)
        captureType: TypeForm[_coconut_typevar_A_7]  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captureName, captureType,) = _coconut.data_field_getters(2)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
    linkArgs = 1  #199 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captureName', 'captureType'))  #199 (line in Coconut source)

_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #202 (line in Coconut source)
if TYPE_CHECKING:  #202 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #202 (line in Coconut source)
        __match_args__ = ('mods', 'paramName', 'paramType')  #202 (line in Coconut source)
        def __new__(cls,  #202 (line in Coconut source)
            mods: 'Modifiers',  #203 (line in Coconut source)
            paramName: 'str',  #204 (line in Coconut source)
            paramType: 'T.Any') -> 'QueryParamOf[_coconut.typing.Any, _coconut.typing.Any]':  #205 (line in Coconut source)
            raise _coconut.NotImplementedError()  #202 (line in Coconut source)
        @_coconut.property  #202 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #202 (line in Coconut source)
            raise _coconut.NotImplementedError()  #202 (line in Coconut source)
        @_coconut.property  #202 (line in Coconut source)
        def paramName(self) -> 'str':  #202 (line in Coconut source)
            raise _coconut.NotImplementedError()  #202 (line in Coconut source)
        @_coconut.property  #202 (line in Coconut source)
        def paramType(self) -> 'T.Any':  #202 (line in Coconut source)
            raise _coconut.NotImplementedError()  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.NamedTuple("QueryParamOf", [("mods", 'Modifiers'), ("paramName", 'str'), ("paramType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #202 (line in Coconut source)
        __slots__ = ()  #202 (line in Coconut source)
class QueryParamOf(_coconut_data_fields_QueryParamOf[_coconut_typevar_S_6, _coconut_typevar_C_6],  #202 (line in Coconut source)
    Combinator[_coconut_typevar_S_6, _coconut_typevar_C_6], _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #206 (line in Coconut source)
    """
    data QueryParam' mods sym a
    -- what a QueryParam is
    """  #210 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('mods', 'paramName', 'paramType')  #202 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #202 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #202 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        mods: Modifiers  #202 (line in Coconut source)
        paramName: str  #202 (line in Coconut source)
        paramType: T.Any  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, paramName, paramType,) = _coconut.data_field_getters(3)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)
    linkArgs = 1  #211 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'paramName', 'paramType'))  #211 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #214 (line in Coconut source)

def QueryParam(name: str, tp: TypeForm[_coconut_typevar_A_8]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],])]:  #214 (line in Coconut source)
    """
    type QueryParam = QueryParam' '[Optional, Strict]
    -- ?name=value, or nothing if it isn't there
    """  #218 (line in Coconut source)
    return QueryParamOf([Optional, Strict], name, tp)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam)  #214 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #222 (line in Coconut source)

@T.overload  #222 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_9]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_9],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_9],])]:  # pyright: ignore[reportOverlappingOverload]  #223 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #222 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #224 (line in Coconut source)

@T.overload  #224 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_10]) -> QueryParamOf[(_coconut.typing.Tuple[_coconut_typevar_A_10,]), (_coconut.typing.Tuple[_coconut_typevar_A_10,])]:  #225 (line in Coconut source)
    ...  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #224 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #226 (line in Coconut source)

@T.overload  #226 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient], Description])], name: str, tp: TypeForm[_coconut_typevar_A_11]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_11]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_11],])]:  #227 (line in Coconut source)
    ...  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #226 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #228 (line in Coconut source)

@T.overload  #228 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient], Description])], name: str, tp: TypeForm[_coconut_typevar_A_12]) -> QueryParamOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_12],]), (_coconut.typing.Tuple[_coconut_typevar_A_12,])]:  #229 (line in Coconut source)
    ...  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #228 (line in Coconut source)


def QueryParam_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #232 (line in Coconut source)
    """
    data QueryParam' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- QueryParam_([Required], "page", int) is an int (see Servant.API.Modifiers)
    """  #236 (line in Coconut source)
    return QueryParamOf(mods, name, tp)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #232 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #240 (line in Coconut source)
if TYPE_CHECKING:  #240 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_13]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #240 (line in Coconut source)
        __match_args__ = ('paramName', 'paramType')  #240 (line in Coconut source)
        def __new__(cls,  #240 (line in Coconut source)
            paramName: 'str',  #241 (line in Coconut source)
            paramType: 'TypeForm[_coconut_typevar_A_13]'):  #242 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #240 (line in Coconut source)
        @_coconut.property  #240 (line in Coconut source)
        def paramName(self) -> 'str':  #240 (line in Coconut source)
            raise _coconut.NotImplementedError()  #240 (line in Coconut source)
        @_coconut.property  #240 (line in Coconut source)
        def paramType(self) -> 'TypeForm[_coconut_typevar_A_13]':  #240 (line in Coconut source)
            raise _coconut.NotImplementedError()  #240 (line in Coconut source)
else:  #240 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.NamedTuple("QueryParams", [("paramName", 'str'), ("paramType", 'TypeForm[_coconut_typevar_A_13]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #240 (line in Coconut source)
        __slots__ = ()  #240 (line in Coconut source)
class QueryParams(_coconut_data_fields_QueryParams[_coconut_typevar_A_13],  #240 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_13]], T.Tuple[T.Sequence[_coconut_typevar_A_13]]], _coconut.typing.Generic[_coconut_typevar_A_13]):  #243 (line in Coconut source)
    """
    data QueryParams (sym :: Symbol) (a :: Type)
    -- all of ?name=value&name=value (or name[]=value)
    """  #247 (line in Coconut source)
    __slots__ = ()  #240 (line in Coconut source)
    _coconut_is_data = True  #240 (line in Coconut source)
    __match_args__ = ('paramName', 'paramType')  #240 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #240 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #240 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #240 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #240 (line in Coconut source)
    def __eq__(self, other):  #240 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #240 (line in Coconut source)
    def __hash__(self):  #240 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        paramName: str  #240 (line in Coconut source)
        paramType: TypeForm[_coconut_typevar_A_13]  #240 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #240 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #240 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #240 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #240 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #240 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName, paramType,) = _coconut.data_field_getters(2)  #240 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #240 (line in Coconut source)
    linkArgs = 1  #248 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName', 'paramType'))  #248 (line in Coconut source)

class QueryFlag(_coconut.typing.NamedTuple("QueryFlag", [("paramName", 'str')]), Combinator[T.Tuple[bool], T.Tuple[bool]]):  #251 (line in Coconut source)
    """
    data QueryFlag (sym :: Symbol)
    -- whether there's a ?name (without a value, or with "true" or "1")
    """  #255 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('paramName',)  #251 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        paramName: str  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName,) = _coconut.data_field_getters(1)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
    linkArgs = 1  #256 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName',))  #256 (line in Coconut source)

class QueryString(_coconut.collections.namedtuple("QueryString", ()), Combinator[T.Tuple[Query], T.Tuple[Query]]):  #259 (line in Coconut source)
    """
    data QueryString
    -- all of the query string, whatever is in it
    """  #263 (line in Coconut source)


    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ()  #259 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #259 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #259 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)

_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #266 (line in Coconut source)
if TYPE_CHECKING:  #266 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #266 (line in Coconut source)
        __match_args__ = ('mods', 'headerName', 'headerType')  #266 (line in Coconut source)
        def __new__(cls,  #266 (line in Coconut source)
            mods: 'Modifiers',  #267 (line in Coconut source)
            headerName: 'str',  #268 (line in Coconut source)
            headerType: 'T.Any') -> 'HeaderOf[_coconut.typing.Any, _coconut.typing.Any]':  #269 (line in Coconut source)
            raise _coconut.NotImplementedError()  #266 (line in Coconut source)
        @_coconut.property  #266 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #266 (line in Coconut source)
            raise _coconut.NotImplementedError()  #266 (line in Coconut source)
        @_coconut.property  #266 (line in Coconut source)
        def headerName(self) -> 'str':  #266 (line in Coconut source)
            raise _coconut.NotImplementedError()  #266 (line in Coconut source)
        @_coconut.property  #266 (line in Coconut source)
        def headerType(self) -> 'T.Any':  #266 (line in Coconut source)
            raise _coconut.NotImplementedError()  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.NamedTuple("HeaderOf", [("mods", 'Modifiers'), ("headerName", 'str'), ("headerType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #266 (line in Coconut source)
        __slots__ = ()  #266 (line in Coconut source)
class HeaderOf(_coconut_data_fields_HeaderOf[_coconut_typevar_S_7, _coconut_typevar_C_7],  #266 (line in Coconut source)
    Combinator[_coconut_typevar_S_7, _coconut_typevar_C_7], _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #270 (line in Coconut source)
    """
    data Header' mods sym a
    -- what a Header is
    """  #274 (line in Coconut source)


    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('mods', 'headerName', 'headerType')  #266 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        mods: Modifiers  #266 (line in Coconut source)
        headerName: str  #266 (line in Coconut source)
        headerType: T.Any  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, headerName, headerType,) = _coconut.data_field_getters(3)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'headerName', 'headerType'))  #266 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #277 (line in Coconut source)

def Header(name: str, tp: TypeForm[_coconut_typevar_A_14]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],])]:  #277 (line in Coconut source)
    """
    type Header = Header' '[Optional, Strict]
    -- a header of the request, or nothing if it isn't there
    """  #281 (line in Coconut source)
    return HeaderOf([Optional, Strict], name, tp)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header)  #277 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #285 (line in Coconut source)

@T.overload  #285 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_15]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_15],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_15],])]:  # pyright: ignore[reportOverlappingOverload]  #286 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #285 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #287 (line in Coconut source)

@T.overload  #287 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_16]) -> HeaderOf[(_coconut.typing.Tuple[_coconut_typevar_A_16,]), (_coconut.typing.Tuple[_coconut_typevar_A_16,])]:  #288 (line in Coconut source)
    ...  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #287 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #289 (line in Coconut source)

@T.overload  #289 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient], Description])], name: str, tp: TypeForm[_coconut_typevar_A_17]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_17]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_17],])]:  #290 (line in Coconut source)
    ...  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #289 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #291 (line in Coconut source)

@T.overload  #291 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient], Description])], name: str, tp: TypeForm[_coconut_typevar_A_18]) -> HeaderOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_18],]), (_coconut.typing.Tuple[_coconut_typevar_A_18,])]:  #292 (line in Coconut source)
    ...  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #291 (line in Coconut source)


def Header_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #295 (line in Coconut source)
    """
    data Header' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    """  #298 (line in Coconut source)
    return HeaderOf(mods, name, tp)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #295 (line in Coconut source)


class Host(_coconut.typing.NamedTuple("Host", [("hostName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #302 (line in Coconut source)
    """
    data Host (sym :: Symbol)
    -- only for requests to this host
    """  #306 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('hostName',)  #302 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #302 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #302 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        hostName: str  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hostName,) = _coconut.data_field_getters(1)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    serverArgs = 0  #307 (line in Coconut source)
    clientArgs = 0  #308 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hostName',))  #308 (line in Coconut source)

_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #311 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #311 (line in Coconut source)
if TYPE_CHECKING:  #311 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.Tuple['Modifiers', 'ContentTypes', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #311 (line in Coconut source)
        __match_args__ = ('mods', 'contentTypes', 'bodyType')  #311 (line in Coconut source)
        def __new__(cls,  #311 (line in Coconut source)
            mods: 'Modifiers',  #312 (line in Coconut source)
            contentTypes: 'ContentTypes',  #313 (line in Coconut source)
            bodyType: 'T.Any') -> 'ReqBodyOf[_coconut.typing.Any, _coconut.typing.Any]':  #314 (line in Coconut source)
            raise _coconut.NotImplementedError()  #311 (line in Coconut source)
        @_coconut.property  #311 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #311 (line in Coconut source)
            raise _coconut.NotImplementedError()  #311 (line in Coconut source)
        @_coconut.property  #311 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #311 (line in Coconut source)
            raise _coconut.NotImplementedError()  #311 (line in Coconut source)
        @_coconut.property  #311 (line in Coconut source)
        def bodyType(self) -> 'T.Any':  #311 (line in Coconut source)
            raise _coconut.NotImplementedError()  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.NamedTuple("ReqBodyOf", [("mods", 'Modifiers'), ("contentTypes", 'ContentTypes'), ("bodyType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #311 (line in Coconut source)
        __slots__ = ()  #311 (line in Coconut source)
class ReqBodyOf(_coconut_data_fields_ReqBodyOf[_coconut_typevar_S_8, _coconut_typevar_C_8],  #311 (line in Coconut source)
    Combinator[_coconut_typevar_S_8, _coconut_typevar_C_8], _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #315 (line in Coconut source)
    """
    data ReqBody' mods contentTypes a
    -- what a ReqBody is
    """  #319 (line in Coconut source)


    __slots__ = ()  #311 (line in Coconut source)
    _coconut_is_data = True  #311 (line in Coconut source)
    __match_args__ = ('mods', 'contentTypes', 'bodyType')  #311 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #311 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #311 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #311 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #311 (line in Coconut source)
    def __eq__(self, other):  #311 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #311 (line in Coconut source)
    def __hash__(self):  #311 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #311 (line in Coconut source)
    if not TYPE_CHECKING:  #311 (line in Coconut source)
        mods: Modifiers  #311 (line in Coconut source)
        contentTypes: ContentTypes  #311 (line in Coconut source)
        bodyType: T.Any  #311 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #311 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #311 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #311 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #311 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #311 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, contentTypes, bodyType,) = _coconut.data_field_getters(3)  #311 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #311 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'contentTypes', 'bodyType'))  #311 (line in Coconut source)

if TYPE_CHECKING:  #322 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #322 (line in Coconut source)
    def ReqBody(ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_19]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_19,]), (_coconut.typing.Tuple[_coconut_typevar_A_19,])]:  #322 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #322 (line in Coconut source)

        return ReqBodyOf([Required, Strict], ctypes, tp)  #328 (line in Coconut source)


else:  #322 (line in Coconut source)
    @_coconut_match_params('0 ctypes, tp', {"ctypes": 'ContentTypes'})  #322 (line in Coconut source)
    def ReqBody(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #322 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        if not _coconut_match_check_1:  #328 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #328 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #328 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_4  #328 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_1 = True  #328 (line in Coconut source)
            if _coconut_match_check_1:  #328 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #328 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #328 (line in Coconut source)

                return ReqBodyOf([Required, Strict], ctypes, tp)  #328 (line in Coconut source)



        if _coconut_match_check_1 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ReqBody[A]:', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #331 (line in Coconut source)

@T.overload  #331 (line in Coconut source)
def ReqBody_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Strict], T.Type[Required], Description])], ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_20]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_20,]), (_coconut.typing.Tuple[_coconut_typevar_A_20,])]:  # pyright: ignore[reportOverlappingOverload]  #332 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #331 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #333 (line in Coconut source)

@T.overload  #333 (line in Coconut source)
def ReqBody_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required], Description])], ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_21]) -> ReqBodyOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_21],]), (_coconut.typing.Tuple[_coconut_typevar_A_21,])]:  #334 (line in Coconut source)
    ...  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #333 (line in Coconut source)


def ReqBody_(mods: Modifiers, ctypes: ContentTypes, tp: T.Any) -> T.Any:  #337 (line in Coconut source)
    """
    data ReqBody' (mods :: [Type]) (contentTypes :: [Type]) (a :: Type)
    -- ReqBody_([Lenient], [JSON], User) is an Either, for a handler that wants
    --  to know about the ones that can't be parsed
    """  #342 (line in Coconut source)
    return ReqBodyOf(mods, ctypes, tp)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #337 (line in Coconut source)


class RemoteHost(_coconut.collections.namedtuple("RemoteHost", ()), Combinator[T.Tuple[SockAddr], T.Tuple[()]]):  #346 (line in Coconut source)
    """
    data RemoteHost
    -- gives the handler the address that the request is from
    """  #350 (line in Coconut source)
    __slots__ = ()  #346 (line in Coconut source)
    _coconut_is_data = True  #346 (line in Coconut source)
    __match_args__ = ()  #346 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #346 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #346 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #346 (line in Coconut source)
    def __eq__(self, other):  #346 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #346 (line in Coconut source)
    def __hash__(self):  #346 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #346 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #346 (line in Coconut source)
    clientArgs = 0  #351 (line in Coconut source)


class IsSecure(_coconut.collections.namedtuple("IsSecure", ()), Combinator[T.Tuple[bool], T.Tuple[()]]):  #354 (line in Coconut source)
    """
    data IsSecure = Secure | NotSecure
    -- gives the handler whether the request came over HTTPS
    """  #358 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ()  #354 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #354 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #354 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)
    clientArgs = 0  #359 (line in Coconut source)


class HttpVersion(_coconut.collections.namedtuple("HttpVersion", ()), Combinator[T.Tuple[_HttpVersion], T.Tuple[()]]):  #362 (line in Coconut source)
    """
    data HttpVersion = HttpVersion {httpMajor :: Int, httpMinor :: Int}
    -- gives the handler the request's version of HTTP
    """  #366 (line in Coconut source)
    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ()  #362 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #362 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #362 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)
    clientArgs = 0  #367 (line in Coconut source)


class Vault(_coconut.collections.namedtuple("Vault", ()), Combinator[T.Tuple[_Vault.Vault], T.Tuple[()]]):  #370 (line in Coconut source)
    """
    type Vault = Vault RealWorld
    -- gives the handler what middleware has put in the request's vault
    """  #374 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ()  #370 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #370 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #370 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)
    clientArgs = 0  #375 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #378 (line in Coconut source)
if TYPE_CHECKING:  #378 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_22]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #378 (line in Coconut source)
        __match_args__ = ('resourceType',)  #378 (line in Coconut source)
        def __new__(cls, resourceType: 'TypeForm[_coconut_typevar_A_22]'):  #378 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #378 (line in Coconut source)
        @_coconut.property  #378 (line in Coconut source)
        def resourceType(self) -> 'TypeForm[_coconut_typevar_A_22]':  #378 (line in Coconut source)
            raise _coconut.NotImplementedError()  #378 (line in Coconut source)
else:  #378 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.NamedTuple("WithResource", [("resourceType", 'TypeForm[_coconut_typevar_A_22]')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #378 (line in Coconut source)
        __slots__ = ()  #378 (line in Coconut source)
class WithResource(_coconut_data_fields_WithResource[_coconut_typevar_A_22], Combinator[T.Tuple[_coconut_typevar_A_22], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_22]):  #378 (line in Coconut source)
    """
    data WithResource res
    -- gives the handler something from the Acquire in the context (see
    --  Resource, in Servant.Server), which is freed once it's done
    """  #383 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('resourceType',)  #378 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #378 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #378 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        resourceType: TypeForm[_coconut_typevar_A_22]  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resourceType,) = _coconut.data_field_getters(1)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    clientArgs = 0  #384 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resourceType',))  #384 (line in Coconut source)

class Summary(_coconut.typing.NamedTuple("Summary", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #387 (line in Coconut source)
    """
    data Summary (sym :: Symbol)
    -- a few words on what a route is for
    """  #391 (line in Coconut source)
    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ('description',)  #387 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #387 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #387 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        description: str  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)
    serverArgs = 0  #392 (line in Coconut source)
    clientArgs = 0  #393 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #393 (line in Coconut source)

class Description(_coconut.typing.NamedTuple("Description", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]], Modifier):  #396 (line in Coconut source)
    """
    data Description (sym :: Symbol)
    -- more words on what a route is for, or, as one of its modifiers, on what an
    --  argument is: Capture_([Description("Which user")], "id", int)
    """  #401 (line in Coconut source)
    __slots__ = ()  #396 (line in Coconut source)
    _coconut_is_data = True  #396 (line in Coconut source)
    __match_args__ = ('description',)  #396 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #396 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #396 (line in Coconut source)
    def __eq__(self, other):  #396 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #396 (line in Coconut source)
    def __hash__(self):  #396 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #396 (line in Coconut source)
    if not TYPE_CHECKING:  #396 (line in Coconut source)
        description: str  #396 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #396 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #396 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #396 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #396 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #396 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #396 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #396 (line in Coconut source)
    serverArgs = 0  #402 (line in Coconut source)
    clientArgs = 0  #403 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #403 (line in Coconut source)

class OperationId(_coconut.typing.NamedTuple("OperationId", [("operationId", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #406 (line in Coconut source)
    """
    data OperationId (sym :: Symbol)
    -- a name for a route, which programs that are made from a description of
    --  the API call it
    """  #411 (line in Coconut source)
    __slots__ = ()  #406 (line in Coconut source)
    _coconut_is_data = True  #406 (line in Coconut source)
    __match_args__ = ('operationId',)  #406 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #406 (line in Coconut source)
    def __eq__(self, other):  #406 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #406 (line in Coconut source)
    def __hash__(self):  #406 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #406 (line in Coconut source)
    if not TYPE_CHECKING:  #406 (line in Coconut source)
        operationId: str  #406 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #406 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #406 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #406 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #406 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #406 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operationId,) = _coconut.data_field_getters(1)  #406 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #406 (line in Coconut source)
    serverArgs = 0  #412 (line in Coconut source)
    clientArgs = 0  #413 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operationId',))  #413 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #416 (line in Coconut source)
if TYPE_CHECKING:  #416 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #416 (line in Coconut source)
        __match_args__ = ('fragmentType',)  #416 (line in Coconut source)
        def __new__(cls, fragmentType: 'TypeForm[_coconut_typevar_A_23]'):  #416 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #416 (line in Coconut source)
        @_coconut.property  #416 (line in Coconut source)
        def fragmentType(self) -> 'TypeForm[_coconut_typevar_A_23]':  #416 (line in Coconut source)
            raise _coconut.NotImplementedError()  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.NamedTuple("Fragment", [("fragmentType", 'TypeForm[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #416 (line in Coconut source)
        __slots__ = ()  #416 (line in Coconut source)
class Fragment(_coconut_data_fields_Fragment[_coconut_typevar_A_23], Combinator[T.Tuple[()], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_23]):  #416 (line in Coconut source)
    """
    data Fragment (a :: Type)
    -- what comes after the # in a link. (Browsers don't send it, so it's only
    --  an argument in Servant.Links.)
    """  #421 (line in Coconut source)
    __slots__ = ()  #416 (line in Coconut source)
    _coconut_is_data = True  #416 (line in Coconut source)
    __match_args__ = ('fragmentType',)  #416 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #416 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #416 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #416 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #416 (line in Coconut source)
    def __eq__(self, other):  #416 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #416 (line in Coconut source)
    def __hash__(self):  #416 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #416 (line in Coconut source)
    if not TYPE_CHECKING:  #416 (line in Coconut source)
        fragmentType: TypeForm[_coconut_typevar_A_23]  #416 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #416 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #416 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #416 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #416 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #416 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragmentType,) = _coconut.data_field_getters(1)  #416 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #416 (line in Coconut source)
    serverArgs = 0  #422 (line in Coconut source)
    clientArgs = 0  #423 (line in Coconut source)
    linkArgs = 1  #424 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragmentType',))  #424 (line in Coconut source)

class WithNamedContext(_coconut.typing.NamedTuple("WithNamedContext", [("contextName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #427 (line in Coconut source)
    """
    data WithNamedContext (name :: Symbol) (subContext :: [Type]) subApi
    -- WithNamedContext("admin") / api uses what's in the context's
    --  NamedContext("admin", ...) for the API
    """  #432 (line in Coconut source)
    __slots__ = ()  #427 (line in Coconut source)
    _coconut_is_data = True  #427 (line in Coconut source)
    __match_args__ = ('contextName',)  #427 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #427 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #427 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #427 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #427 (line in Coconut source)
    def __eq__(self, other):  #427 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #427 (line in Coconut source)
    def __hash__(self):  #427 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #427 (line in Coconut source)
    if not TYPE_CHECKING:  #427 (line in Coconut source)
        contextName: str  #427 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #427 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #427 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #427 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #427 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #427 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contextName,) = _coconut.data_field_getters(1)  #427 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #427 (line in Coconut source)
    serverArgs = 0  #433 (line in Coconut source)
    clientArgs = 0  #434 (line in Coconut source)


# Authentication:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contextName',))  #434 (line in Coconut source)

class BasicAuthData(_coconut.typing.NamedTuple("BasicAuthData", [("basicAuthUsername", 'bytes'), ("basicAuthPassword", 'bytes')])):  #440 (line in Coconut source)
    """
    data BasicAuthData = BasicAuthData {basicAuthUsername :: ByteString, basicAuthPassword :: ByteString}
    """  #443 (line in Coconut source)

    __slots__ = ()  #440 (line in Coconut source)
    _coconut_is_data = True  #440 (line in Coconut source)
    __match_args__ = ('basicAuthUsername', 'basicAuthPassword')  #440 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #440 (line in Coconut source)
    def __eq__(self, other):  #440 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #440 (line in Coconut source)
    def __hash__(self):  #440 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #440 (line in Coconut source)
    if not TYPE_CHECKING:  #440 (line in Coconut source)
        basicAuthUsername: bytes  #440 (line in Coconut source)
        basicAuthPassword: bytes  #440 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #440 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #440 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #440 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #440 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (basicAuthUsername, basicAuthPassword,) = _coconut.data_field_getters(2)  #440 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #440 (line in Coconut source)

    def __repr__(self) -> str:  #445 (line in Coconut source)
        return f"BasicAuthData({self.basicAuthUsername!r}, <REDACTED>)"  #445 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('basicAuthUsername', 'basicAuthPassword'))  #445 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #448 (line in Coconut source)
if TYPE_CHECKING:  #448 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_24]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_24]):  #448 (line in Coconut source)
        __match_args__ = ('realm', 'userType')  #448 (line in Coconut source)
        def __new__(cls,  #448 (line in Coconut source)
            realm: 'str',  #449 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_24]'):  #450 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #448 (line in Coconut source)
        @_coconut.property  #448 (line in Coconut source)
        def realm(self) -> 'str':  #448 (line in Coconut source)
            raise _coconut.NotImplementedError()  #448 (line in Coconut source)
        @_coconut.property  #448 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_24]':  #448 (line in Coconut source)
            raise _coconut.NotImplementedError()  #448 (line in Coconut source)
else:  #448 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.NamedTuple("BasicAuth", [("realm", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_24]')]), _coconut.typing.Generic[_coconut_typevar_A_24]):  #448 (line in Coconut source)
        __slots__ = ()  #448 (line in Coconut source)
class BasicAuth(_coconut_data_fields_BasicAuth[_coconut_typevar_A_24],  #448 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_24], T.Tuple[BasicAuthData]], _coconut.typing.Generic[_coconut_typevar_A_24]):  #451 (line in Coconut source)
    """
    data BasicAuth (realm :: Symbol) (userData :: Type)
    -- a name and password, that a BasicAuthCheck in the context turns into a
    --  user. A client has a BasicAuthData as its argument.
    """  #456 (line in Coconut source)


    __slots__ = ()  #448 (line in Coconut source)
    _coconut_is_data = True  #448 (line in Coconut source)
    __match_args__ = ('realm', 'userType')  #448 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #448 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #448 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #448 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #448 (line in Coconut source)
    def __eq__(self, other):  #448 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #448 (line in Coconut source)
    def __hash__(self):  #448 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #448 (line in Coconut source)
    if not TYPE_CHECKING:  #448 (line in Coconut source)
        realm: str  #448 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_24]  #448 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #448 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #448 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #448 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #448 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #448 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (realm, userType,) = _coconut.data_field_getters(2)  #448 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #448 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('realm', 'userType'))  #448 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #459 (line in Coconut source)
if TYPE_CHECKING:  #459 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.Tuple['_coconut_typevar_A_25', '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_25]):  #459 (line in Coconut source)
        __match_args__ = ('authClientData', 'authenticate')  #459 (line in Coconut source)
        def __new__(cls, authClientData: '_coconut_typevar_A_25', authenticate: '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]'):  #459 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #459 (line in Coconut source)
        @_coconut.property  #459 (line in Coconut source)
        def authClientData(self) -> '_coconut_typevar_A_25':  #459 (line in Coconut source)
            raise _coconut.NotImplementedError()  #459 (line in Coconut source)
        @_coconut.property  #459 (line in Coconut source)
        def authenticate(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]':  #459 (line in Coconut source)
            raise _coconut.NotImplementedError()  #459 (line in Coconut source)
else:  #459 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.NamedTuple("AuthenticatedRequest", [("authClientData", '_coconut_typevar_A_25'), ("authenticate", '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_25]):  #459 (line in Coconut source)
        __slots__ = ()  #459 (line in Coconut source)
class AuthenticatedRequest(_coconut_data_fields_AuthenticatedRequest[_coconut_typevar_A_25], _coconut.typing.Generic[_coconut_typevar_A_25]):  #459 (line in Coconut source)
    """
    newtype AuthenticatedRequest a = AuthenticatedRequest {unAuthReq :: (AuthClientData a, AuthClientData a -> Request -> Request)}
    -- see mkAuthenticatedRequest
    """  #463 (line in Coconut source)


    __slots__ = ()  #459 (line in Coconut source)
    _coconut_is_data = True  #459 (line in Coconut source)
    __match_args__ = ('authClientData', 'authenticate')  #459 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #459 (line in Coconut source)
    def __eq__(self, other):  #459 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #459 (line in Coconut source)
    def __hash__(self):  #459 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #459 (line in Coconut source)
    if not TYPE_CHECKING:  #459 (line in Coconut source)
        authClientData: _coconut_typevar_A_25  #459 (line in Coconut source)
        authenticate: _coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]  #459 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #459 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #459 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #459 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #459 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #459 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authClientData, authenticate,) = _coconut.data_field_getters(2)  #459 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #459 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authClientData', 'authenticate'))  #459 (line in Coconut source)

_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #466 (line in Coconut source)
if TYPE_CHECKING:  #466 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_26]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_26]):  #466 (line in Coconut source)
        __match_args__ = ('tag', 'userType')  #466 (line in Coconut source)
        def __new__(cls,  #466 (line in Coconut source)
            tag: 'str',  #467 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_26]'):  #468 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #466 (line in Coconut source)
        @_coconut.property  #466 (line in Coconut source)
        def tag(self) -> 'str':  #466 (line in Coconut source)
            raise _coconut.NotImplementedError()  #466 (line in Coconut source)
        @_coconut.property  #466 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_26]':  #466 (line in Coconut source)
            raise _coconut.NotImplementedError()  #466 (line in Coconut source)
else:  #466 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.NamedTuple("AuthProtect", [("tag", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_26]')]), _coconut.typing.Generic[_coconut_typevar_A_26]):  #466 (line in Coconut source)
        __slots__ = ()  #466 (line in Coconut source)
class AuthProtect(_coconut_data_fields_AuthProtect[_coconut_typevar_A_26],  #466 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_26], T.Tuple[AuthenticatedRequest[T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_26]):  #469 (line in Coconut source)
    """
    data AuthProtect (tag :: k)
    -- any other way to turn a request into a user, by an AuthHandler in the
    --  context. A client has an AuthenticatedRequest as its argument.
    """  #474 (line in Coconut source)


# Endpoints:


    __slots__ = ()  #466 (line in Coconut source)
    _coconut_is_data = True  #466 (line in Coconut source)
    __match_args__ = ('tag', 'userType')  #466 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #466 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #466 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #466 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #466 (line in Coconut source)
    def __eq__(self, other):  #466 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #466 (line in Coconut source)
    def __hash__(self):  #466 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #466 (line in Coconut source)
    if not TYPE_CHECKING:  #466 (line in Coconut source)
        tag: str  #466 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_26]  #466 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #466 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #466 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #466 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #466 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #466 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, userType,) = _coconut.data_field_getters(2)  #466 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #466 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'userType'))  #466 (line in Coconut source)

_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #480 (line in Coconut source)
if TYPE_CHECKING:  #480 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.Tuple['StdMethod', 'int', 'ContentTypes', 'TypeForm[_coconut_typevar_A_27]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #480 (line in Coconut source)
        __match_args__ = ('method', 'status', 'contentTypes', 'result')  #480 (line in Coconut source)
        def __new__(cls,  #480 (line in Coconut source)
            method: 'StdMethod',  #481 (line in Coconut source)
            status: 'int',  #482 (line in Coconut source)
            contentTypes: 'ContentTypes',  #483 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_27]'):  #484 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #480 (line in Coconut source)
        @_coconut.property  #480 (line in Coconut source)
        def method(self) -> 'StdMethod':  #480 (line in Coconut source)
            raise _coconut.NotImplementedError()  #480 (line in Coconut source)
        @_coconut.property  #480 (line in Coconut source)
        def status(self) -> 'int':  #480 (line in Coconut source)
            raise _coconut.NotImplementedError()  #480 (line in Coconut source)
        @_coconut.property  #480 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #480 (line in Coconut source)
            raise _coconut.NotImplementedError()  #480 (line in Coconut source)
        @_coconut.property  #480 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_27]':  #480 (line in Coconut source)
            raise _coconut.NotImplementedError()  #480 (line in Coconut source)
else:  #480 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.NamedTuple("Verb", [("method", 'StdMethod'), ("status", 'int'), ("contentTypes", 'ContentTypes'), ("result", 'TypeForm[_coconut_typevar_A_27]')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #480 (line in Coconut source)
        __slots__ = ()  #480 (line in Coconut source)
class Verb(_coconut_data_fields_Verb[_coconut_typevar_A_27],  #480 (line in Coconut source)
    Endpoint[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #485 (line in Coconut source)
    """
    data Verb (method :: k1) (statusCode :: Nat) (contentTypes :: [Type]) (a :: Type)
    -- Get([JSON], User) is Verb(GET(), 200, [JSON], User)
    """  #489 (line in Coconut source)


    __slots__ = ()  #480 (line in Coconut source)
    _coconut_is_data = True  #480 (line in Coconut source)
    __match_args__ = ('method', 'status', 'contentTypes', 'result')  #480 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #480 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #480 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #480 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #480 (line in Coconut source)
    def __eq__(self, other):  #480 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #480 (line in Coconut source)
    def __hash__(self):  #480 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #480 (line in Coconut source)
    if not TYPE_CHECKING:  #480 (line in Coconut source)
        method: StdMethod  #480 (line in Coconut source)
        status: int  #480 (line in Coconut source)
        contentTypes: ContentTypes  #480 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_27]  #480 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #480 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #480 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #480 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #480 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #480 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, contentTypes, result,) = _coconut.data_field_getters(4)  #480 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #480 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'contentTypes', 'result'))  #480 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #498 (line in Coconut source)
class VerbOf(_coconut.typing.NamedTuple("VerbOf", [("method", 'StdMethod'), ("status", 'int')])):  #492 (line in Coconut source)
    """
    What makes a Verb with this method and status: Get([JSON], User). The type
    can be WithHeaders([...], User), and NoContent if there isn't anything.
    """  #496 (line in Coconut source)

    __slots__ = ()  #492 (line in Coconut source)
    _coconut_is_data = True  #492 (line in Coconut source)
    __match_args__ = ('method', 'status')  #492 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #492 (line in Coconut source)
    def __eq__(self, other):  #492 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #492 (line in Coconut source)
    def __hash__(self):  #492 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #492 (line in Coconut source)
    if not TYPE_CHECKING:  #492 (line in Coconut source)
        method: StdMethod  #492 (line in Coconut source)
        status: int  #492 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #492 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #492 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #492 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #492 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #492 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status,) = _coconut.data_field_getters(2)  #492 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #492 (line in Coconut source)

    if TYPE_CHECKING:  #498 (line in Coconut source)
        @_coconut.typing.overload  #498 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: TypeForm[_coconut_typevar_A_28]) -> Verb[_coconut_typevar_A_28]:  #498 (line in Coconut source)

            return Verb(  #502 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #503 (line in Coconut source)


#: type Get = Verb 'GET 200
        @_coconut.typing.overload  #498 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: T.Any) -> Verb[T.Any]:  #498 (line in Coconut source)

            return Verb(  #502 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #503 (line in Coconut source)



        def __call__(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #498 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #498 (line in Coconut source)
    else:  #498 (line in Coconut source)
        @_coconut_match_params('0 self, contentTypes, result')  #498 (line in Coconut source)
        def __call__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #498 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #498 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #498 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #498 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #498 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #498 (line in Coconut source)
            if not _coconut_match_check_2:  #502 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("contentTypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #502 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contentTypes")  #502 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #502 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #502 (line in Coconut source)
                    _coconut_match_set_name_contentTypes = _coconut_match_temp_7  #502 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #502 (line in Coconut source)
                    if not _coconut_match_kwargs:  #502 (line in Coconut source)
                        _coconut_match_check_2 = True  #502 (line in Coconut source)
                if _coconut_match_check_2:  #502 (line in Coconut source)
                    self = _coconut_match_set_name_self  #502 (line in Coconut source)
                    contentTypes = _coconut_match_set_name_contentTypes  #502 (line in Coconut source)
                    result = _coconut_match_set_name_result  #502 (line in Coconut source)

                    return Verb(  #502 (line in Coconut source)
                        self.method, self.status, contentTypes, result)  #503 (line in Coconut source)




            if _coconut_match_check_2 is False:  #498 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __call__[A]:', _coconut_match_args, _coconut_match_kwargs)  #498 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status'))  #502 (line in Coconut source)

Get = VerbOf(GET(), 200)  #508 (line in Coconut source)
#: type Post = Verb 'POST 200
Post = VerbOf(POST(), 200)  #510 (line in Coconut source)
#: type Put = Verb 'PUT 200
Put = VerbOf(PUT(), 200)  #512 (line in Coconut source)
#: type Delete = Verb 'DELETE 200
Delete = VerbOf(DELETE(), 200)  #514 (line in Coconut source)
#: type Patch = Verb 'PATCH 200
Patch = VerbOf(PATCH(), 200)  #516 (line in Coconut source)
#: type PostCreated = Verb 'POST 201
PostCreated = VerbOf(POST(), 201)  #518 (line in Coconut source)
#: type PutCreated = Verb 'PUT 201
PutCreated = VerbOf(PUT(), 201)  #520 (line in Coconut source)
#: type GetAccepted = Verb 'GET 202
GetAccepted = VerbOf(GET(), 202)  #522 (line in Coconut source)
#: type PostAccepted = Verb 'POST 202
PostAccepted = VerbOf(POST(), 202)  #524 (line in Coconut source)
#: type DeleteAccepted = Verb 'DELETE 202
DeleteAccepted = VerbOf(DELETE(), 202)  #526 (line in Coconut source)
#: type PatchAccepted = Verb 'PATCH 202
PatchAccepted = VerbOf(PATCH(), 202)  #528 (line in Coconut source)
#: type PutAccepted = Verb 'PUT 202
PutAccepted = VerbOf(PUT(), 202)  #530 (line in Coconut source)
#: type GetNonAuthoritative = Verb 'GET 203
GetNonAuthoritative = VerbOf(GET(), 203)  #532 (line in Coconut source)
#: type PostNonAuthoritative = Verb 'POST 203
PostNonAuthoritative = VerbOf(POST(), 203)  #534 (line in Coconut source)
#: type DeleteNonAuthoritative = Verb 'DELETE 203
DeleteNonAuthoritative = VerbOf(DELETE(), 203)  #536 (line in Coconut source)
#: type PatchNonAuthoritative = Verb 'PATCH 203
PatchNonAuthoritative = VerbOf(PATCH(), 203)  #538 (line in Coconut source)
#: type PutNonAuthoritative = Verb 'PUT 203
PutNonAuthoritative = VerbOf(PUT(), 203)  #540 (line in Coconut source)
#: type GetResetContent = Verb 'GET 205
GetResetContent = VerbOf(GET(), 205)  #542 (line in Coconut source)
#: type PostResetContent = Verb 'POST 205
PostResetContent = VerbOf(POST(), 205)  #544 (line in Coconut source)
#: type GetPartialContent = Verb 'GET 206
GetPartialContent = VerbOf(GET(), 206)  #546 (line in Coconut source)


class NoContentVerb(_coconut.typing.NamedTuple("NoContentVerb", [("method", 'StdMethod')]), Endpoint[NoContent]):  #549 (line in Coconut source)
    """
    data NoContentVerb (method :: k1)
    -- a status of 204, and no body, whatever the request accepts
    """  #553 (line in Coconut source)


#: type GetNoContent = NoContentVerb 'GET
    __slots__ = ()  #549 (line in Coconut source)
    _coconut_is_data = True  #549 (line in Coconut source)
    __match_args__ = ('method',)  #549 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #549 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #549 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #549 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #549 (line in Coconut source)
    def __eq__(self, other):  #549 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #549 (line in Coconut source)
    def __hash__(self):  #549 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #549 (line in Coconut source)
    if not TYPE_CHECKING:  #549 (line in Coconut source)
        method: StdMethod  #549 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #549 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #549 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #549 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #549 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #549 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #549 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #549 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #549 (line in Coconut source)

GetNoContent = NoContentVerb(GET())  #557 (line in Coconut source)
#: type PostNoContent = NoContentVerb 'POST
PostNoContent = NoContentVerb(POST())  #559 (line in Coconut source)
#: type DeleteNoContent = NoContentVerb 'DELETE
DeleteNoContent = NoContentVerb(DELETE())  #561 (line in Coconut source)
#: type PatchNoContent = NoContentVerb 'PATCH
PatchNoContent = NoContentVerb(PATCH())  #563 (line in Coconut source)
#: type PutNoContent = NoContentVerb 'PUT
PutNoContent = NoContentVerb(PUT())  #565 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #568 (line in Coconut source)
if TYPE_CHECKING:  #568 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.Tuple['int', '_coconut_typevar_A_29'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_29]):  #568 (line in Coconut source)
        __match_args__ = ('status', 'result')  #568 (line in Coconut source)
        def __new__(cls, status: 'int', result: '_coconut_typevar_A_29'):  #568 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #568 (line in Coconut source)
        @_coconut.property  #568 (line in Coconut source)
        def status(self) -> 'int':  #568 (line in Coconut source)
            raise _coconut.NotImplementedError()  #568 (line in Coconut source)
        @_coconut.property  #568 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_29':  #568 (line in Coconut source)
            raise _coconut.NotImplementedError()  #568 (line in Coconut source)
else:  #568 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.NamedTuple("WithStatus", [("status", 'int'), ("result", '_coconut_typevar_A_29')]), _coconut.typing.Generic[_coconut_typevar_A_29]):  #568 (line in Coconut source)
        __slots__ = ()  #568 (line in Coconut source)
class WithStatus(_coconut_data_fields_WithStatus[_coconut_typevar_A_29], _coconut.typing.Generic[_coconut_typevar_A_29]):  #568 (line in Coconut source)
    """
    newtype WithStatus (k :: Nat) a = WithStatus a
    -- a UVerb's result: one of its statuses, and a value of that one's type
    """  #572 (line in Coconut source)


    __slots__ = ()  #568 (line in Coconut source)
    _coconut_is_data = True  #568 (line in Coconut source)
    __match_args__ = ('status', 'result')  #568 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #568 (line in Coconut source)
    def __eq__(self, other):  #568 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #568 (line in Coconut source)
    def __hash__(self):  #568 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #568 (line in Coconut source)
    if not TYPE_CHECKING:  #568 (line in Coconut source)
        status: int  #568 (line in Coconut source)
        result: _coconut_typevar_A_29  #568 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #568 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #568 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #568 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #568 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #568 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, result,) = _coconut.data_field_getters(2)  #568 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #568 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'result'))  #568 (line in Coconut source)

class UVerb(_coconut.typing.NamedTuple("UVerb", [("method", 'StdMethod'), ("contentTypes", 'ContentTypes'), ("results", 'T.Mapping[int, T.Any]')]),  #575 (line in Coconut source)
    Endpoint[WithStatus[T.Any]]):  #579 (line in Coconut source)
    """
    data UVerb (method :: StdMethod) (contentTypes :: [Type]) (as :: [Type])
    -- results of several types, one for each status:
    --  UVerb(GET(), [JSON], {200: User, 303: WithHeaders([...], NoContent), 404: str}),
    --  whose handler ends with WithStatus(200, user)
    """  #585 (line in Coconut source)


    __slots__ = ()  #575 (line in Coconut source)
    _coconut_is_data = True  #575 (line in Coconut source)
    __match_args__ = ('method', 'contentTypes', 'results')  #575 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #575 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #575 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #575 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #575 (line in Coconut source)
    def __eq__(self, other):  #575 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #575 (line in Coconut source)
    def __hash__(self):  #575 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #575 (line in Coconut source)
    if not TYPE_CHECKING:  #575 (line in Coconut source)
        method: StdMethod  #575 (line in Coconut source)
        contentTypes: ContentTypes  #575 (line in Coconut source)
        results: T.Mapping[int, T.Any]  #575 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #575 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #575 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #575 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #575 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #575 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, contentTypes, results,) = _coconut.data_field_getters(3)  #575 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #575 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'contentTypes', 'results'))  #575 (line in Coconut source)

class Raw(_coconut.collections.namedtuple("Raw", ()), Api[Application, T.Callable[[T.Any,], ClientM[Response[bytes]]]]):  #588 (line in Coconut source)
    """
    data Raw
    -- any application of Network.Wai. The path that it's given is what's left
    --  of it. A client has the method as an argument.
    """  #593 (line in Coconut source)


    __slots__ = ()  #588 (line in Coconut source)
    _coconut_is_data = True  #588 (line in Coconut source)
    __match_args__ = ()  #588 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #588 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #588 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #588 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #588 (line in Coconut source)
    def __eq__(self, other):  #588 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #588 (line in Coconut source)
    def __hash__(self):  #588 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #588 (line in Coconut source)
    if not TYPE_CHECKING:  #588 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #588 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #588 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #588 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #588 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #588 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #588 (line in Coconut source)

class EmptyAPI(_coconut.collections.namedtuple("EmptyAPI", ()), Api[T.Any, T.Any]):  #596 (line in Coconut source)
    """
    data EmptyAPI = EmptyAPI
    -- an API that there isn't anything in
    """  #600 (line in Coconut source)


    __slots__ = ()  #596 (line in Coconut source)
    _coconut_is_data = True  #596 (line in Coconut source)
    __match_args__ = ()  #596 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #596 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #596 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #596 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #596 (line in Coconut source)
    def __eq__(self, other):  #596 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #596 (line in Coconut source)
    def __hash__(self):  #596 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #596 (line in Coconut source)
    if not TYPE_CHECKING:  #596 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #596 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #596 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #596 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #596 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #596 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #596 (line in Coconut source)

class NamedRoutes(_coconut.typing.NamedTuple("NamedRoutes", [("routes", 'T.Any')]), Api[T.Any, T.Any]):  #603 (line in Coconut source)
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
    """  #620 (line in Coconut source)

    __slots__ = ()  #603 (line in Coconut source)
    _coconut_is_data = True  #603 (line in Coconut source)
    __match_args__ = ('routes',)  #603 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #603 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #603 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #603 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #603 (line in Coconut source)
    def __eq__(self, other):  #603 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #603 (line in Coconut source)
    def __hash__(self):  #603 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #603 (line in Coconut source)
    if not TYPE_CHECKING:  #603 (line in Coconut source)
        routes: T.Any  #603 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #603 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #603 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #603 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #603 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #603 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (routes,) = _coconut.data_field_getters(1)  #603 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #603 (line in Coconut source)

    def named(self) -> T.Dict[str, Api[T.Any, T.Any]]:  #622 (line in Coconut source)
        """The routes, by name, in the order that they were written in."""  #623 (line in Coconut source)
        return {name: x for name, x in vars(self.routes).items() if (isinstance)(x, Api)}  #624 (line in Coconut source)


# Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('routes',))  #624 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #630 (line in Coconut source)
if TYPE_CHECKING:  #630 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.Tuple['StdMethod', 'int', 'T.Any', 'T.Type[Accept]', 'TypeForm[_coconut_typevar_A_30]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #630 (line in Coconut source)
        __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #630 (line in Coconut source)
        def __new__(cls,  #630 (line in Coconut source)
            method: 'StdMethod',  #631 (line in Coconut source)
            status: 'int',  #632 (line in Coconut source)
            framing: 'T.Any',  #633 (line in Coconut source)
            contentType: 'T.Type[Accept]',  #634 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_30]'):  #635 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #630 (line in Coconut source)
        @_coconut.property  #630 (line in Coconut source)
        def method(self) -> 'StdMethod':  #630 (line in Coconut source)
            raise _coconut.NotImplementedError()  #630 (line in Coconut source)
        @_coconut.property  #630 (line in Coconut source)
        def status(self) -> 'int':  #630 (line in Coconut source)
            raise _coconut.NotImplementedError()  #630 (line in Coconut source)
        @_coconut.property  #630 (line in Coconut source)
        def framing(self) -> 'T.Any':  #630 (line in Coconut source)
            raise _coconut.NotImplementedError()  #630 (line in Coconut source)
        @_coconut.property  #630 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #630 (line in Coconut source)
            raise _coconut.NotImplementedError()  #630 (line in Coconut source)
        @_coconut.property  #630 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_30]':  #630 (line in Coconut source)
            raise _coconut.NotImplementedError()  #630 (line in Coconut source)
else:  #630 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.NamedTuple("StreamOf", [("method", 'StdMethod'), ("status", 'int'), ("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("result", 'TypeForm[_coconut_typevar_A_30]')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #630 (line in Coconut source)
        __slots__ = ()  #630 (line in Coconut source)
class StreamOf(_coconut_data_fields_StreamOf[_coconut_typevar_A_30],  #630 (line in Coconut source)
    Endpoint[ConduitT[T.Any, _coconut_typevar_A_30, T.Any]], _coconut.typing.Generic[_coconut_typevar_A_30]):  #636 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    """  #639 (line in Coconut source)


    __slots__ = ()  #630 (line in Coconut source)
    _coconut_is_data = True  #630 (line in Coconut source)
    __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #630 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #630 (line in Coconut source)
    def __eq__(self, other):  #630 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #630 (line in Coconut source)
    def __hash__(self):  #630 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #630 (line in Coconut source)
    if not TYPE_CHECKING:  #630 (line in Coconut source)
        method: StdMethod  #630 (line in Coconut source)
        status: int  #630 (line in Coconut source)
        framing: T.Any  #630 (line in Coconut source)
        contentType: T.Type[Accept]  #630 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_30]  #630 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #630 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #630 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #630 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #630 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #630 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, framing, contentType, result,) = _coconut.data_field_getters(5)  #630 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #630 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'framing', 'contentType', 'result'))  #630 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #642 (line in Coconut source)

def Stream(  #642 (line in Coconut source)
    method: StdMethod,  #643 (line in Coconut source)
    status: int,  #644 (line in Coconut source)
    framing: T.Any,  #645 (line in Coconut source)
    contentType: T.Type[Accept],  #646 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_31]  #647 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_31]:  #648 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    -- values that are sent as they're made, by a conduit (or from any iterable):
    --  see Servant.API.Stream
    """  #653 (line in Coconut source)
    return StreamOf(method, status, framing, contentType, tp)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Stream)  #642 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #657 (line in Coconut source)

def StreamGet(  #657 (line in Coconut source)
    framing: T.Any,  #658 (line in Coconut source)
    contentType: T.Type[Accept],  #659 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_32]  #660 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_32]:  #661 (line in Coconut source)
    """
    type StreamGet = Stream 'GET 200
    -- StreamGet(NewlineFraming, JSON, User)
    """  #665 (line in Coconut source)
    return StreamOf(GET(), 200, framing, contentType, tp)  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamGet)  #657 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #669 (line in Coconut source)

def StreamPost(  #669 (line in Coconut source)
    framing: T.Any,  #670 (line in Coconut source)
    contentType: T.Type[Accept],  #671 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_33]  #672 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_33]:  #673 (line in Coconut source)
    """
    type StreamPost = Stream 'POST 200
    """  #676 (line in Coconut source)
    return StreamOf(POST(), 200, framing, contentType, tp)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamPost)  #669 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #680 (line in Coconut source)
if TYPE_CHECKING:  #680 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.Tuple['T.Any', 'T.Type[Accept]', 'T.Type[_coconut_typevar_A_34]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34]):  #680 (line in Coconut source)
        __match_args__ = ('framing', 'contentType', 'bodyType')  #680 (line in Coconut source)
        def __new__(cls, framing: 'T.Any', contentType: 'T.Type[Accept]', bodyType: 'T.Type[_coconut_typevar_A_34]'):  #680 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #680 (line in Coconut source)
        @_coconut.property  #680 (line in Coconut source)
        def framing(self) -> 'T.Any':  #680 (line in Coconut source)
            raise _coconut.NotImplementedError()  #680 (line in Coconut source)
        @_coconut.property  #680 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #680 (line in Coconut source)
            raise _coconut.NotImplementedError()  #680 (line in Coconut source)
        @_coconut.property  #680 (line in Coconut source)
        def bodyType(self) -> 'T.Type[_coconut_typevar_A_34]':  #680 (line in Coconut source)
            raise _coconut.NotImplementedError()  #680 (line in Coconut source)
else:  #680 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.NamedTuple("StreamBody", [("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("bodyType", 'T.Type[_coconut_typevar_A_34]')]), _coconut.typing.Generic[_coconut_typevar_A_34]):  #680 (line in Coconut source)
        __slots__ = ()  #680 (line in Coconut source)
class StreamBody(_coconut_data_fields_StreamBody[_coconut_typevar_A_34], Combinator[  #680 (line in Coconut source)
    T.Tuple[ConduitT[T.Any, _coconut_typevar_A_34, T.Any]], T.Tuple[ConduitT[T.Any, _coconut_typevar_A_34, T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_34]):  #681 (line in Coconut source)
    """
    data StreamBody' (mods :: [Type]) (framing :: Type) (contentType :: Type) (a :: Type)
    -- a body that's read as it arrives, which is a conduit
    """  #686 (line in Coconut source)


# What there is in an API:


    __slots__ = ()  #680 (line in Coconut source)
    _coconut_is_data = True  #680 (line in Coconut source)
    __match_args__ = ('framing', 'contentType', 'bodyType')  #680 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #680 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #680 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #680 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #680 (line in Coconut source)
    def __eq__(self, other):  #680 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #680 (line in Coconut source)
    def __hash__(self):  #680 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #680 (line in Coconut source)
    if not TYPE_CHECKING:  #680 (line in Coconut source)
        framing: T.Any  #680 (line in Coconut source)
        contentType: T.Type[Accept]  #680 (line in Coconut source)
        bodyType: T.Type[_coconut_typevar_A_34]  #680 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #680 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #680 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #680 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #680 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #680 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (framing, contentType, bodyType,) = _coconut.data_field_getters(3)  #680 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #680 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('framing', 'contentType', 'bodyType'))  #680 (line in Coconut source)

class Route(_coconut.typing.NamedTuple("Route", [("parts", 'T.Tuple[T.Any, ...]'), ("endpoint", 'Api[T.Any, T.Any]'), ("handle", '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]')])):  #692 (line in Coconut source)
    """
    One way through an API: what there is along it, what's at the end, and how
    to find what handles it in the API's server, given all of its arguments.
    """  #700 (line in Coconut source)


    __slots__ = ()  #692 (line in Coconut source)
    _coconut_is_data = True  #692 (line in Coconut source)
    __match_args__ = ('parts', 'endpoint', 'handle')  #692 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #692 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #692 (line in Coconut source)
    def __eq__(self, other):  #692 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #692 (line in Coconut source)
    def __hash__(self):  #692 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #692 (line in Coconut source)
    if not TYPE_CHECKING:  #692 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #692 (line in Coconut source)
        endpoint: Api[T.Any, T.Any]  #692 (line in Coconut source)
        handle: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]  #692 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #692 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #692 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #692 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #692 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #692 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, endpoint, handle,) = _coconut.data_field_getters(3)  #692 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #692 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'endpoint', 'handle'))  #692 (line in Coconut source)

def countArgs(parts: T.Tuple[T.Any, ...], kind: str) -> int:  #703 (line in Coconut source)
    """
    How many arguments some parts have, of a kind that's "serverArgs",
    "clientArgs", or "linkArgs".
    """  #707 (line in Coconut source)
    return sum((0 if (isinstance)(part, str) else getattr(part, kind) for part in parts))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countArgs)  #703 (line in Coconut source)


@_coconut_tco  #711 (line in Coconut source)
def _through(route: Route, choose: _coconut.typing.Callable[[T.Any], T.Any]) -> Route:  #711 (line in Coconut source)
    """A route of one of an API's parts, whose server is chosen from the whole one."""  #712 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(handle=lambda server, args: route.handle(choose(server), args))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #711 (line in Coconut source)


@_coconut_tco  #716 (line in Coconut source)
def _after_parts(parts: T.Tuple[T.Any, ...], n: int, route: Route) -> Route:  #716 (line in Coconut source)
    """A route that has n arguments before it, for some parts, which its server is a function of."""  #717 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(  #718 (line in Coconut source)
        parts=(*parts, *route.parts),  #719 (line in Coconut source)
        handle=lambda server, args: route.handle(  #720 (line in Coconut source)
            server(*args[:n]) if n else server, args[n:]))  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_parts)  #716 (line in Coconut source)


if TYPE_CHECKING:  #726 (line in Coconut source)
    def routesOf(api: Api[T.Any, T.Any]) -> T.List[Route]:  #726 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #726 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #734 (line in Coconut source)
            apis = api.apis  #733 (line in Coconut source)
            return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #734 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #736 (line in Coconut source)
            _coconut_case_api_0 = api  #736 (line in Coconut source)
            return [  #737 (line in Coconut source)
                _through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #738 (line in Coconut source)
                for name, inner in _coconut_case_api_0.named().items()  #739 (line in Coconut source)
                for route in routesOf(inner)]  #740 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #742 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_0) and _coconut.bool():  #742 (line in Coconut source)
            _coconut_case_parts_0 = api.path  #743 (line in Coconut source)
            _coconut_case_end_0 = api.api  #743 (line in Coconut source)
            return [Route(_coconut_case_parts_0, _coconut_case_end_0, lambda server, args: server(*args)),]  #743 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #745 (line in Coconut source)
            _coconut_case_api_1 = _coconut_sentinel  #745 (line in Coconut source)
            _coconut_case_parts_1 = api.path  #746 (line in Coconut source)
            return [_after_parts(_coconut_case_parts_1, countArgs(_coconut_case_parts_1, "serverArgs"), route)  #746 (line in Coconut source)
                for route in routesOf(_coconut_case_api_1)]  #747 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #749 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_1):  #749 (line in Coconut source)
            _coconut_case_end_1 = api  #749 (line in Coconut source)
            return [Route((), _coconut_case_end_1, lambda server, _: server()),]  #749 (line in Coconut source)
        if _coconut.isinstance(api, EmptyAPI):  #750 (line in Coconut source)
            return []  #750 (line in Coconut source)
        _coconut_case_end_2 = api  #751 (line in Coconut source)
        return [Route((), _coconut_case_end_2, lambda server, _: server),]  #751 (line in Coconut source)


else:  #726 (line in Coconut source)
    @_coconut_match_params('0 api', {"api": 'Api[T.Any, T.Any]', "return": 'T.List[Route]'})  #726 (line in Coconut source)
    def routesOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #726 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #726 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #726 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #726 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #726 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #726 (line in Coconut source)
        if not _coconut_match_check_3:  #733 (line in Coconut source)
            if _coconut_match_args_len == 1:  #733 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #733 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Several):  #733 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Several, 'Several', 1)  #733 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #733 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_10[0]  #733 (line in Coconut source)
                        if not _coconut_match_kwargs:  #733 (line in Coconut source)
                            _coconut_match_check_3 = True  #733 (line in Coconut source)
            if _coconut_match_check_3:  #733 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #733 (line in Coconut source)

                return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #734 (line in Coconut source)

        if not _coconut_match_check_3:  #736 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #736 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)):  #736 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #736 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, NamedRoutes):  #736 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_11  #736 (line in Coconut source)
                    if not _coconut_match_kwargs:  #736 (line in Coconut source)
                        _coconut_match_check_3 = True  #736 (line in Coconut source)
            if _coconut_match_check_3:  #736 (line in Coconut source)
                api = _coconut_match_set_name_api  #736 (line in Coconut source)

                return [_through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #738 (line in Coconut source)
                    for name, inner in api.named().items()  #739 (line in Coconut source)
                    for route in routesOf(inner)]  #740 (line in Coconut source)

        if not _coconut_match_check_3:  #742 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #742 (line in Coconut source)
            if _coconut_match_args_len == 1:  #742 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #742 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Under):  #742 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Under, 'Under', 2)  #742 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #742 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_13[0]  #742 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_13[1], Endpoint):  #742 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_13[1]  #742 (line in Coconut source)
                            if not _coconut_match_kwargs:  #742 (line in Coconut source)
                                _coconut_match_check_3 = True  #742 (line in Coconut source)
            if _coconut_match_check_3:  #742 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #742 (line in Coconut source)
                end = _coconut_match_set_name_end  #742 (line in Coconut source)

                return [Route(parts, end, lambda server, args: server(*args)),]  #743 (line in Coconut source)

        if not _coconut_match_check_3:  #745 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #745 (line in Coconut source)
            if _coconut_match_args_len == 1:  #745 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #745 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Under):  #745 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Under, 'Under', 2)  #745 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #745 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_15[0]  #745 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_15[1]  #745 (line in Coconut source)
                        if not _coconut_match_kwargs:  #745 (line in Coconut source)
                            _coconut_match_check_3 = True  #745 (line in Coconut source)
            if _coconut_match_check_3:  #745 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #745 (line in Coconut source)
                api = _coconut_match_set_name_api  #745 (line in Coconut source)

                return [_after_parts(parts, countArgs(parts, "serverArgs"), route)  #746 (line in Coconut source)
                    for route in routesOf(api)]  #747 (line in Coconut source)

        if not _coconut_match_check_3:  #749 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #749 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #749 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #749 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Endpoint):  #749 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_16  #749 (line in Coconut source)
                    if not _coconut_match_kwargs:  #749 (line in Coconut source)
                        _coconut_match_check_3 = True  #749 (line in Coconut source)
            if _coconut_match_check_3:  #749 (line in Coconut source)
                end = _coconut_match_set_name_end  #749 (line in Coconut source)

                return [Route((), end, lambda server, _: server()),]  #749 (line in Coconut source)

        if not _coconut_match_check_3:  #750 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #750 (line in Coconut source)
            if _coconut_match_args_len == 1:  #750 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #750 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, EmptyAPI):  #750 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, EmptyAPI, 'EmptyAPI', 0)  #750 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #750 (line in Coconut source)
                        if not _coconut_match_kwargs:  #750 (line in Coconut source)
                            _coconut_match_check_3 = True  #750 (line in Coconut source)
            if _coconut_match_check_3:  #750 (line in Coconut source)

                return []  #750 (line in Coconut source)

        if not _coconut_match_check_3:  #751 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #751 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #751 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #751 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_19  #751 (line in Coconut source)
                if not _coconut_match_kwargs:  #751 (line in Coconut source)
                    _coconut_match_check_3 = True  #751 (line in Coconut source)
            if _coconut_match_check_3:  #751 (line in Coconut source)
                end = _coconut_match_set_name_end  #751 (line in Coconut source)

                return [Route((), end, lambda server, _: server),]  #751 (line in Coconut source)



        if _coconut_match_check_3 is False:  #726 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def routesOf:', _coconut_match_args, _coconut_match_kwargs)  #726 (line in Coconut source)




if TYPE_CHECKING:  #754 (line in Coconut source)
    @_coconut_tco  #754 (line in Coconut source)
    def eachRoute(api: Api[T.Any, T.Any], state: T.Any, kind: str, always: bool, supply: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any], finish: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #754 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #754 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #769 (line in Coconut source)
            apis = api.apis  #769 (line in Coconut source)
            return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #770 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #771 (line in Coconut source)
            _coconut_case_api_2 = api  #771 (line in Coconut source)
            return _types.SimpleNamespace(**{  #771 (line in Coconut source)
                name: eachRoute(inner, state, kind, always, supply, finish)  #772 (line in Coconut source)
                for name, inner in _coconut_case_api_2.named().items()})  #773 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #775 (line in Coconut source)
            parts = api.path  #775 (line in Coconut source)
            _coconut_case_api_3 = api.api  #775 (line in Coconut source)
            ends = (isinstance)(_coconut_case_api_3, Endpoint)  #776 (line in Coconut source)
            after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #777 (line in Coconut source)
            rest = lambda args: finish(_coconut_case_api_3, after(args)) if ends else eachRoute(  #778 (line in Coconut source)
                _coconut_case_api_3, after(args), kind, always, supply, finish)  #779 (line in Coconut source)
            return (  #781 (line in Coconut source)
                (lambda *args: rest(args))  #782 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always)  #783 (line in Coconut source)
                else rest(()))  #784 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #786 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_2):  #787 (line in Coconut source)
            _coconut_case_end_3 = api  #787 (line in Coconut source)
            return ((lambda: finish(_coconut_case_end_3, state)) if always else finish(_coconut_case_end_3, state))  #787 (line in Coconut source)
        _coconut_case_end_4 = api  #789 (line in Coconut source)
        return finish(_coconut_case_end_4, state)  #789 (line in Coconut source)


else:  #754 (line in Coconut source)
    @_coconut_tco  #754 (line in Coconut source)
    @_coconut_match_params('0 api, state, kind, always, supply, finish', {"api": 'Api[T.Any, T.Any]', "state": 'T.Any', "kind": 'str', "always": 'bool', "supply": '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any]', "finish": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "return": 'T.Any'})  #760 (line in Coconut source)
    def eachRoute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #754 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #754 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #754 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #754 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #754 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #754 (line in Coconut source)
        if not _coconut_match_check_4:  #769 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #769 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #769 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #769 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #769 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #769 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #769 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #769 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #769 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Several):  #769 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_20, Several, 'Several', 1)  #769 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_21  #769 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_22  #769 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_23  #769 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_24  #769 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_25  #769 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #769 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_26[0]  #769 (line in Coconut source)
                        if not _coconut_match_kwargs:  #769 (line in Coconut source)
                            _coconut_match_check_4 = True  #769 (line in Coconut source)
            if _coconut_match_check_4:  #769 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #769 (line in Coconut source)
                state = _coconut_match_set_name_state  #769 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #769 (line in Coconut source)
                always = _coconut_match_set_name_always  #769 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #769 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #769 (line in Coconut source)

                return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #770 (line in Coconut source)

        if not _coconut_match_check_4:  #771 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #771 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #771 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #771 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #771 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #771 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #771 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #771 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #771 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, NamedRoutes):  #771 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_27  #771 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_28  #771 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_29  #771 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_30  #771 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_31  #771 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_32  #771 (line in Coconut source)
                    if not _coconut_match_kwargs:  #771 (line in Coconut source)
                        _coconut_match_check_4 = True  #771 (line in Coconut source)
            if _coconut_match_check_4:  #771 (line in Coconut source)
                api = _coconut_match_set_name_api  #771 (line in Coconut source)
                state = _coconut_match_set_name_state  #771 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #771 (line in Coconut source)
                always = _coconut_match_set_name_always  #771 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #771 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #771 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #771 (line in Coconut source)
                    name: eachRoute(inner, state, kind, always, supply, finish)  #772 (line in Coconut source)
                    for name, inner in api.named().items()})  #773 (line in Coconut source)

        if not _coconut_match_check_4:  #775 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #775 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #775 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #775 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #775 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #775 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #775 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #775 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #775 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Under):  #775 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_33, Under, 'Under', 2)  #775 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_34  #775 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_35  #775 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_36  #775 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_37  #775 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_38  #775 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #775 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_39[0]  #775 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_39[1]  #775 (line in Coconut source)
                        if not _coconut_match_kwargs:  #775 (line in Coconut source)
                            _coconut_match_check_4 = True  #775 (line in Coconut source)
            if _coconut_match_check_4:  #775 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #775 (line in Coconut source)
                api = _coconut_match_set_name_api  #775 (line in Coconut source)
                state = _coconut_match_set_name_state  #775 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #775 (line in Coconut source)
                always = _coconut_match_set_name_always  #775 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #775 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #775 (line in Coconut source)

                ends = (isinstance)(api, Endpoint)  #776 (line in Coconut source)
                after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #777 (line in Coconut source)
                rest = lambda args: finish(api, after(args)) if ends else eachRoute(  #778 (line in Coconut source)
                    api, after(args), kind, always, supply, finish)  #779 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always):  #783 (line in Coconut source)
                    return (lambda *args: rest(args))  #782 (line in Coconut source)
                return _coconut_tail_call_of(rest)(())  #784 (line in Coconut source)

        if not _coconut_match_check_4:  #786 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #786 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ("always" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #786 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #786 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #786 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #786 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_args[3]  #786 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #786 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_40  #786 (line in Coconut source)
                    if not _coconut_match_kwargs:  #786 (line in Coconut source)
                        _coconut_match_check_4 = True  #786 (line in Coconut source)
            if _coconut_match_check_4:  #786 (line in Coconut source)
                end = _coconut_match_set_name_end  #786 (line in Coconut source)
                state = _coconut_match_set_name_state  #786 (line in Coconut source)
                always = _coconut_match_set_name_always  #786 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #786 (line in Coconut source)

                if always:  #787 (line in Coconut source)
                    return (lambda: finish(end, state))  #787 (line in Coconut source)
                return _coconut_tail_call_of(finish)(end, state)  #787 (line in Coconut source)

        if not _coconut_match_check_4:  #789 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #789 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #789 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #789 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #789 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #789 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_match_temp_41  #789 (line in Coconut source)
                if not _coconut_match_kwargs:  #789 (line in Coconut source)
                    _coconut_match_check_4 = True  #789 (line in Coconut source)
            if _coconut_match_check_4:  #789 (line in Coconut source)
                end = _coconut_match_set_name_end  #789 (line in Coconut source)
                state = _coconut_match_set_name_state  #789 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #789 (line in Coconut source)

                return _coconut_tail_call_of(finish)(end, state)  #789 (line in Coconut source)



        if _coconut_match_check_4 is False:  #754 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eachRoute:', _coconut_match_args, _coconut_match_kwargs)  #754 (line in Coconut source)




if TYPE_CHECKING:  #792 (line in Coconut source)
    @_coconut_tco  #792 (line in Coconut source)
    def hoistRoutes(api: Api[T.Any, T.Any], kind: str, nat: _coconut.typing.Callable[[T.Any], T.Any], handlers: T.Any) -> T.Any:  #792 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #792 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #803 (line in Coconut source)
            apis = api.apis  #803 (line in Coconut source)
            return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #804 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #805 (line in Coconut source)
            _coconut_case_api_4 = api  #805 (line in Coconut source)
            return _types.SimpleNamespace(**{  #805 (line in Coconut source)
                name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #806 (line in Coconut source)
                for name, inner in _coconut_case_api_4.named().items()})  #807 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #809 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_3) and _coconut.bool():  #810 (line in Coconut source)
            _coconut_case_handler_0 = handlers  #814 (line in Coconut source)
            return lambda *args: nat(_coconut_case_handler_0(*args))  #814 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #815 (line in Coconut source)
            _coconut_case_api_5 = _coconut_sentinel  #815 (line in Coconut source)
            parts = api.path  #815 (line in Coconut source)
            go = _coconut_partial(hoistRoutes, _coconut_case_api_5, kind, nat)  #816 (line in Coconut source)
            return (lambda *args: go(handlers(*args))) if countArgs(parts, kind) else go(handlers)  #817 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #818 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_4):  #818 (line in Coconut source)
            _coconut_case_handler_1 = handlers  #818 (line in Coconut source)
            return lambda: nat(_coconut_case_handler_1())  #818 (line in Coconut source)
        _coconut_case_item_0 = api  #819 (line in Coconut source)
        if kind == "clientArgs" and _coconut.bool():  #819 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Raw)  #819 (line in Coconut source)
            _coconut_case_handler_2 = handlers  #819 (line in Coconut source)
            return lambda method: nat(_coconut_case_handler_2(method))  #819 (line in Coconut source)
        _coconut_case_handler_3 = handlers  #820 (line in Coconut source)
        return _coconut_case_handler_3  #820 (line in Coconut source)


else:  #792 (line in Coconut source)
    @_coconut_tco  #792 (line in Coconut source)
    @_coconut_match_params('0 api, kind, nat, handlers', {"api": 'Api[T.Any, T.Any]', "kind": 'str', "nat": '_coconut.typing.Callable[[T.Any], T.Any]', "handlers": 'T.Any', "return": 'T.Any'})  #796 (line in Coconut source)
    def hoistRoutes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #792 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #792 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #792 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #792 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #792 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #792 (line in Coconut source)
        if not _coconut_match_check_5:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #803 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #803 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #803 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #803 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #803 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #803 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Several):  #803 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_42, Several, 'Several', 1)  #803 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_43  #803 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_44  #803 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_45  #803 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #803 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_46[0]  #803 (line in Coconut source)
                        if not _coconut_match_kwargs:  #803 (line in Coconut source)
                            _coconut_match_check_5 = True  #803 (line in Coconut source)
            if _coconut_match_check_5:  #803 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #803 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #803 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #803 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #803 (line in Coconut source)

                return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #804 (line in Coconut source)

        if not _coconut_match_check_5:  #805 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #805 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #805 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #805 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #805 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #805 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #805 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, NamedRoutes):  #805 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_47  #805 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_48  #805 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_49  #805 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_50  #805 (line in Coconut source)
                    if not _coconut_match_kwargs:  #805 (line in Coconut source)
                        _coconut_match_check_5 = True  #805 (line in Coconut source)
            if _coconut_match_check_5:  #805 (line in Coconut source)
                api = _coconut_match_set_name_api  #805 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #805 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #805 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #805 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #805 (line in Coconut source)
                    name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #806 (line in Coconut source)
                    for name, inner in api.named().items()})  #807 (line in Coconut source)

        if not _coconut_match_check_5:  #809 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #809 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #809 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #809 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #809 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #809 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Under):  #809 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_51, Under, 'Under', 2)  #809 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_52  #809 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_53  #809 (line in Coconut source)
                    if (_coconut_match_temp_54 is not None) and (  #809 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_54[1], Endpoint)):  #810 (line in Coconut source)
                        if not _coconut_match_kwargs:  #809 (line in Coconut source)
                            _coconut_match_check_5 = True  #809 (line in Coconut source)
            if _coconut_match_check_5:  #809 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #809 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #809 (line in Coconut source)

                return lambda *args: nat(handler(*args))  #814 (line in Coconut source)

        if not _coconut_match_check_5:  #815 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #815 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #815 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #815 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #815 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #815 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #815 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Under):  #815 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_55, Under, 'Under', 2)  #815 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_56  #815 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_57  #815 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_58  #815 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #815 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_59[0]  #815 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_59[1]  #815 (line in Coconut source)
                        if not _coconut_match_kwargs:  #815 (line in Coconut source)
                            _coconut_match_check_5 = True  #815 (line in Coconut source)
            if _coconut_match_check_5:  #815 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #815 (line in Coconut source)
                api = _coconut_match_set_name_api  #815 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #815 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #815 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #815 (line in Coconut source)

                go = _coconut_partial(hoistRoutes, api, kind, nat)  #816 (line in Coconut source)
                if countArgs(parts, kind):  #817 (line in Coconut source)
                    return (lambda *args: go(handlers(*args)))  #817 (line in Coconut source)
                return _coconut_tail_call_of(go)(handlers)  #817 (line in Coconut source)

        if not _coconut_match_check_5:  #818 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #818 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #818 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #818 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #818 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #818 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_60  #818 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_61  #818 (line in Coconut source)
                    if not _coconut_match_kwargs:  #818 (line in Coconut source)
                        _coconut_match_check_5 = True  #818 (line in Coconut source)
            if _coconut_match_check_5:  #818 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #818 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #818 (line in Coconut source)

                return lambda: nat(handler())  #818 (line in Coconut source)

        if not _coconut_match_check_5:  #819 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #819 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #819 (line in Coconut source)
                if _coconut_match_args[1] == "clientArgs":  #819 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #819 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #819 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #819 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Raw):  #819 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_62, Raw, 'Raw', 0)  #819 (line in Coconut source)
                        _coconut_match_set_name_nat = _coconut_match_temp_63  #819 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_64  #819 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #819 (line in Coconut source)
                            if not _coconut_match_kwargs:  #819 (line in Coconut source)
                                _coconut_match_check_5 = True  #819 (line in Coconut source)
            if _coconut_match_check_5:  #819 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #819 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #819 (line in Coconut source)

                return lambda method: nat(handler(method))  #819 (line in Coconut source)

        if not _coconut_match_check_5:  #820 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #820 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #820 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #820 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_66  #820 (line in Coconut source)
                if not _coconut_match_kwargs:  #820 (line in Coconut source)
                    _coconut_match_check_5 = True  #820 (line in Coconut source)
            if _coconut_match_check_5:  #820 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #820 (line in Coconut source)

                return handler  #820 (line in Coconut source)



        if _coconut_match_check_5 is False:  #792 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hoistRoutes:', _coconut_match_args, _coconut_match_kwargs)  #792 (line in Coconut source)




def _checked(  #823 (line in Coconut source)
    parts: T.Tuple[T.Any, ...],  #824 (line in Coconut source)
    kind: str,  #825 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #826 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #827 (line in Coconut source)
    wants = [part for part in parts if countArgs((part,), kind)]  #828 (line in Coconut source)
    if len(args) != len(wants):  #829 (line in Coconut source)
        raise TypeError(  #830 (line in Coconut source)
            f"this route takes {len(wants)} arguments ({', '.join(map(repr, wants))}), but {len(args)} were given")  #831 (line in Coconut source)
    return args  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #823 (line in Coconut source)


if TYPE_CHECKING:  #836 (line in Coconut source)
    @_coconut_tco  #836 (line in Coconut source)
    def _after(parts: T.Any, args: T.Any, state: T.Any, kind: str, supply: T.Any) -> T.Any:  #836 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #836 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #839 (line in Coconut source)
            return state  #839 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) >= 1:  #840 (line in Coconut source)
            part = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #840 (line in Coconut source)
            rest = _coconut.tuple(parts)[1:]  #840 (line in Coconut source)
            n = countArgs((part,), kind)  #841 (line in Coconut source)
            return _after(rest, args[n:], supply(part, args[:n], state), kind, supply)  #842 (line in Coconut source)


        raise _coconut.NotImplementedError  #836 (line in Coconut source)
else:  #836 (line in Coconut source)
    @_coconut_tco  #836 (line in Coconut source)
    @_coconut_match_params('1 parts, args, state, kind, supply', {"parts": 'T.Any', "args": 'T.Any', "state": 'T.Any', "kind": 'str', "supply": 'T.Any', "return": 'T.Any'})  #837 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #836 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #836 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #836 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #836 (line in Coconut source)
        while True:  #836 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #836 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #836 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #836 (line in Coconut source)
            if not _coconut_match_check_6:  #839 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("state" not in _coconut_match_kwargs):  #839 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #839 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[2]  #839 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 0):  #839 (line in Coconut source)
                        if not _coconut_match_kwargs:  #839 (line in Coconut source)
                            _coconut_match_check_6 = True  #839 (line in Coconut source)
                if _coconut_match_check_6:  #839 (line in Coconut source)
                    state = _coconut_match_set_name_state  #839 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #839 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #839 (line in Coconut source)

                    return state  #839 (line in Coconut source)

            if not _coconut_match_check_6:  #840 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)):  #840 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #840 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #840 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #840 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("kind")  #840 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #840 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) >= 1):  #840 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_68[0]  #840 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_69  #840 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_70  #840 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_71  #840 (line in Coconut source)
                        _coconut_match_set_name_supply = _coconut_match_temp_72  #840 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut.tuple(_coconut_match_temp_68)[1:]  #840 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_73  #840 (line in Coconut source)
                        if not _coconut_match_kwargs:  #840 (line in Coconut source)
                            _coconut_match_check_6 = True  #840 (line in Coconut source)
                if _coconut_match_check_6:  #840 (line in Coconut source)
                    part = _coconut_match_set_name_part  #840 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #840 (line in Coconut source)
                    args = _coconut_match_set_name_args  #840 (line in Coconut source)
                    state = _coconut_match_set_name_state  #840 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #840 (line in Coconut source)
                    supply = _coconut_match_set_name_supply  #840 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #840 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #840 (line in Coconut source)

                    n = countArgs((part,), kind)  #841 (line in Coconut source)
                    try:  #842 (line in Coconut source)
                        _coconut_tre_check_0 = _after is _coconut_recursive_func_0  #842 (line in Coconut source)
                    except _coconut.NameError:  #842 (line in Coconut source)
                        _coconut_tre_check_0 = False  #842 (line in Coconut source)
                    if _coconut_tre_check_0:  #842 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(rest, args[n:], supply(part, args[:n], state), kind, supply)  #842 (line in Coconut source)
                        continue  #842 (line in Coconut source)
                    else:  #842 (line in Coconut source)
                        return _coconut_tail_call_of(_after)(rest, args[n:], supply(part, args[:n], state), kind, supply)  #842 (line in Coconut source)




            if _coconut_match_check_6 is False:  #836 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after:', _coconut_match_args, _coconut_match_kwargs)  #836 (line in Coconut source)
            return None  #836 (line in Coconut source)

    _coconut_recursive_func_0 = _after  #836 (line in Coconut source)



__all__ = [  #845 (line in Coconut source)
    "Api",  #846 (line in Coconut source)
    "Endpoint",  #847 (line in Coconut source)
    "Several",  #848 (line in Coconut source)
    "Under",  #849 (line in Coconut source)
    "Combinator",  #850 (line in Coconut source)
    "Steps",  #851 (line in Coconut source)
    "CaptureOf",  #852 (line in Coconut source)
    "Capture",  #853 (line in Coconut source)
    "Capture_",  #854 (line in Coconut source)
    "CaptureAll",  #855 (line in Coconut source)
    "QueryParamOf",  #856 (line in Coconut source)
    "QueryParam",  #857 (line in Coconut source)
    "QueryParam_",  #858 (line in Coconut source)
    "QueryParams",  #859 (line in Coconut source)
    "QueryFlag",  #860 (line in Coconut source)
    "QueryString",  #861 (line in Coconut source)
    "HeaderOf",  #862 (line in Coconut source)
    "Header",  #863 (line in Coconut source)
    "Header_",  #864 (line in Coconut source)
    "Host",  #865 (line in Coconut source)
    "ReqBodyOf",  #866 (line in Coconut source)
    "ReqBody",  #867 (line in Coconut source)
    "ReqBody_",  #868 (line in Coconut source)
    "RemoteHost",  #869 (line in Coconut source)
    "IsSecure",  #870 (line in Coconut source)
    "HttpVersion",  #871 (line in Coconut source)
    "Vault",  #872 (line in Coconut source)
    "WithResource",  #873 (line in Coconut source)
    "Summary",  #874 (line in Coconut source)
    "Description",  #875 (line in Coconut source)
    "OperationId",  #876 (line in Coconut source)
    "Fragment",  #877 (line in Coconut source)
    "WithNamedContext",  #878 (line in Coconut source)
    "BasicAuthData",  #879 (line in Coconut source)
    "BasicAuth",  #880 (line in Coconut source)
    "AuthenticatedRequest",  #881 (line in Coconut source)
    "AuthProtect",  #882 (line in Coconut source)
    "Verb",  #883 (line in Coconut source)
    "VerbOf",  #884 (line in Coconut source)
    "Get",  #885 (line in Coconut source)
    "Post",  #886 (line in Coconut source)
    "Put",  #887 (line in Coconut source)
    "Delete",  #888 (line in Coconut source)
    "Patch",  #889 (line in Coconut source)
    "PostCreated",  #890 (line in Coconut source)
    "PutCreated",  #891 (line in Coconut source)
    "GetAccepted",  #892 (line in Coconut source)
    "PostAccepted",  #893 (line in Coconut source)
    "DeleteAccepted",  #894 (line in Coconut source)
    "PatchAccepted",  #895 (line in Coconut source)
    "PutAccepted",  #896 (line in Coconut source)
    "GetNonAuthoritative",  #897 (line in Coconut source)
    "PostNonAuthoritative",  #898 (line in Coconut source)
    "DeleteNonAuthoritative",  #899 (line in Coconut source)
    "PatchNonAuthoritative",  #900 (line in Coconut source)
    "PutNonAuthoritative",  #901 (line in Coconut source)
    "GetResetContent",  #902 (line in Coconut source)
    "PostResetContent",  #903 (line in Coconut source)
    "GetPartialContent",  #904 (line in Coconut source)
    "NoContentVerb",  #905 (line in Coconut source)
    "GetNoContent",  #906 (line in Coconut source)
    "PostNoContent",  #907 (line in Coconut source)
    "DeleteNoContent",  #908 (line in Coconut source)
    "PatchNoContent",  #909 (line in Coconut source)
    "PutNoContent",  #910 (line in Coconut source)
    "WithStatus",  #911 (line in Coconut source)
    "UVerb",  #912 (line in Coconut source)
    "Raw",  #913 (line in Coconut source)
    "EmptyAPI",  #914 (line in Coconut source)
    "NamedRoutes",  #915 (line in Coconut source)
    "StreamOf",  #916 (line in Coconut source)
    "Stream",  #917 (line in Coconut source)
    "StreamGet",  #918 (line in Coconut source)
    "StreamPost",  #919 (line in Coconut source)
    "StreamBody",  #920 (line in Coconut source)
    "Route",  #921 (line in Coconut source)
    "countArgs",  #922 (line in Coconut source)
    "routesOf",  #923 (line in Coconut source)
    "eachRoute",  #924 (line in Coconut source)
    "hoistRoutes"]  #925 (line in Coconut source)
