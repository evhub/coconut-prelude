#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1be40f84

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.Servant.API.Modifiers import Modifiers  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Optional  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Required  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Strict  #15 (line in Coconut source)
from prelude.Servant.Internal import ClientM  #16 (line in Coconut source)
from prelude.Servant.Internal import Handler  #16 (line in Coconut source)
from prelude.Servant.Internal import Response  #16 (line in Coconut source)
from prelude.typevars import TypeForm  #17 (line in Coconut source)
import prelude.Data.Vault.Lazy as _Vault  #18 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    _None = _coconut.TypeAliasType("_None", '(_coconut.typing.Tuple[()])')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _None = _coconut_type_alias('_None', '(_coconut.typing.Tuple[()])', _coconut.globals())  #20 (line in Coconut source)


# APIs:


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_Ss_0 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_0")  #42 (line in Coconut source)
_coconut_typevar_Cs_0 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_0")  #42 (line in Coconut source)
_coconut_typevar_S2_0 = _coconut.typing.TypeVar("_coconut_typevar_S2_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_C2_0 = _coconut.typing.TypeVar("_coconut_typevar_C2_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_S2_1 = _coconut.typing.TypeVar("_coconut_typevar_S2_1", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_C2_1 = _coconut.typing.TypeVar("_coconut_typevar_C2_1", infer_variance=True)  #48 (line in Coconut source)
class Api(_coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_C_0]):  #25 (line in Coconut source)
    """
    An API, whose server is an S, and whose client is a C: Haskell's ServerT api
    Handler and Client ClientM api.

    A route's are functions of its arguments, in the order they're written, to
    a Handler and to a ClientM. For several APIs, they're tuples.
    """  #32 (line in Coconut source)

    def _served_by(self, _: _coconut_typevar_S_0, /) -> None:  #34 (line in Coconut source)
        """(For type checkers: whatever is a server for this has to be an S.)"""  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __rtruediv__(self, path: str) -> Api[_coconut_typevar_S_0, _coconut_typevar_C_0]:  #37 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(  #37 (line in Coconut source)
            T.Any, Under(_parts(path), self))  #38 (line in Coconut source)


    @T.overload  #41 (line in Coconut source)
    def __or__(  #42 (line in Coconut source)
        self: Several[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_0]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_0]]],  #43 (line in Coconut source)
        other: Api[_coconut_typevar_S2_0, _coconut_typevar_C2_0]  #44 (line in Coconut source)
        ) -> Several[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_0], _coconut_typevar_S2_0], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_0], _coconut_typevar_C2_0]]:  #45 (line in Coconut source)
        ...  #42 (line in Coconut source)


    @T.overload  #47 (line in Coconut source)
    def __or__(self, other: Api[_coconut_typevar_S2_1, _coconut_typevar_C2_1]) -> Several[(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_S2_1]), (_coconut.typing.Tuple[_coconut_typevar_C_0, _coconut_typevar_C2_1])]:  #48 (line in Coconut source)
        ...  #48 (line in Coconut source)


    def __or__(self, other: T.Any) -> T.Any:  #50 (line in Coconut source)
        return Several((*self.apis, other) if (isinstance)(self, Several) else (self, other))  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)
class Endpoint(Api[T.Callable[[], Handler[_coconut_typevar_A_0]], T.Callable[[], ClientM[_coconut_typevar_A_0]]], _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
    """What comes at the end of a route, and says what it results in."""  #55 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_Several(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #58 (line in Coconut source)
        __match_args__ = ('apis',)  #58 (line in Coconut source)
        def __new__(cls, apis: 'T.Tuple[T.Any, ...]') -> 'Several[_coconut.typing.Any, _coconut.typing.Any]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def apis(self) -> 'T.Tuple[T.Any, ...]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_Several(_coconut.typing.NamedTuple("Several", [("apis", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class Several(_coconut_data_fields_Several[_coconut_typevar_S_1, _coconut_typevar_C_1], Api[_coconut_typevar_S_1, _coconut_typevar_C_1], _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #58 (line in Coconut source)
    """
    data a :<|> b = a :<|> b
    -- one API or another, written as a | b (or a | b | c, whose server is a
    --  tuple of three)
    """  #63 (line in Coconut source)


    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('apis',)  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        apis: T.Tuple[T.Any, ...]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apis,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apis',))  #58 (line in Coconut source)

_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.Tuple['T.Tuple[T.Any, ...]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #66 (line in Coconut source)
        __match_args__ = ('path', 'api')  #66 (line in Coconut source)
        def __new__(cls, path: 'T.Tuple[T.Any, ...]', api: 'T.Any') -> 'Under[_coconut.typing.Any, _coconut.typing.Any]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def path(self) -> 'T.Tuple[T.Any, ...]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def api(self) -> 'T.Any':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.NamedTuple("Under", [("path", 'T.Tuple[T.Any, ...]'), ("api", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class Under(_coconut_data_fields_Under[_coconut_typevar_S_2, _coconut_typevar_C_2], Api[_coconut_typevar_S_2, _coconut_typevar_C_2], _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #66 (line in Coconut source)
    """
    data path :> api
    -- an API with something before it, written as path / api
    """  #70 (line in Coconut source)


# What can come before an endpoint:


    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('path', 'api')  #66 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        path: T.Tuple[T.Any, ...]  #66 (line in Coconut source)
        api: T.Any  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, api,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'api'))  #66 (line in Coconut source)

_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_Ss_1 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_1")  # pyright: ignore[reportOverlappingOverload]  #93 (line in Coconut source)
_coconut_typevar_Cs_1 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_1")  # pyright: ignore[reportOverlappingOverload]  #93 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #93 (line in Coconut source)
_coconut_typevar_S2_2 = _coconut.typing.TypeVar("_coconut_typevar_S2_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #98 (line in Coconut source)
_coconut_typevar_C2_2 = _coconut.typing.TypeVar("_coconut_typevar_C2_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #98 (line in Coconut source)
_coconut_typevar_Ss_2 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_2")  # pyright: ignore[reportOverlappingOverload]  #103 (line in Coconut source)
_coconut_typevar_S2_3 = _coconut.typing.TypeVar("_coconut_typevar_S2_3", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #103 (line in Coconut source)
_coconut_typevar_C2_3 = _coconut.typing.TypeVar("_coconut_typevar_C2_3", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #103 (line in Coconut source)
_coconut_typevar_Cs_2 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_2")  # pyright: ignore[reportOverlappingOverload]  #108 (line in Coconut source)
_coconut_typevar_S2_4 = _coconut.typing.TypeVar("_coconut_typevar_S2_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #108 (line in Coconut source)
_coconut_typevar_C2_4 = _coconut.typing.TypeVar("_coconut_typevar_C2_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #108 (line in Coconut source)
_coconut_typevar_Ss_3 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_3")  #113 (line in Coconut source)
_coconut_typevar_Cs_3 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_3")  #113 (line in Coconut source)
_coconut_typevar_S2_5 = _coconut.typing.TypeVar("_coconut_typevar_S2_5", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_C2_5 = _coconut.typing.TypeVar("_coconut_typevar_C2_5", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_Ss_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_4")  #122 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_Ss_5 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_5")  #125 (line in Coconut source)
_coconut_typevar_Cs_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_4")  #125 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #125 (line in Coconut source)
class Combinator(_coconut.typing.Generic[_coconut_typevar_S_3, _coconut_typevar_C_3]):  #76 (line in Coconut source)
    """
    A part of a route that isn't its end. S and C are tuples of the types of the
    arguments that a server and a client have for it (none, or one). A new one
    is a subclass that has these numbers, and the methods that Servant.Server,
    Servant.Client, and Servant.Links ask for.
    """  #82 (line in Coconut source)

    serverArgs: int = 1  #84 (line in Coconut source)
    clientArgs: int = 1  #85 (line in Coconut source)
    linkArgs: int = 0  #86 (line in Coconut source)

    def __rtruediv__(self, path: str) -> Combinator[_coconut_typevar_S_3, _coconut_typevar_C_3]:  #88 (line in Coconut source)
        return Steps(  #88 (line in Coconut source)
            (*_parts(path), *_parts(self)))  #89 (line in Coconut source)


    @T.overload  #92 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_1]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_1]]], other: Endpoint[_coconut_typevar_A_1]) -> Api[T.Callable[[*_coconut_typevar_Ss_1,], Handler[_coconut_typevar_A_1]], T.Callable[[*_coconut_typevar_Cs_1,], ClientM[_coconut_typevar_A_1]]]:  # pyright: ignore[reportOverlappingOverload]  #93 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #93 (line in Coconut source)


    @T.overload  #97 (line in Coconut source)
    def __truediv__(self: Combinator[_None, _None], other: Api[_coconut_typevar_S2_2, _coconut_typevar_C2_2]) -> Api[_coconut_typevar_S2_2, _coconut_typevar_C2_2]:  # pyright: ignore[reportOverlappingOverload]  #98 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #98 (line in Coconut source)


    @T.overload  #102 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_2]], _None], other: Api[_coconut_typevar_S2_3, _coconut_typevar_C2_3]) -> Api[T.Callable[[*_coconut_typevar_Ss_2,], _coconut_typevar_S2_3], _coconut_typevar_C2_3]:  # pyright: ignore[reportOverlappingOverload]  #103 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #103 (line in Coconut source)


    @T.overload  #107 (line in Coconut source)
    def __truediv__(self: Combinator[_None, T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_2]]], other: Api[_coconut_typevar_S2_4, _coconut_typevar_C2_4]) -> Api[_coconut_typevar_S2_4, T.Callable[[*_coconut_typevar_Cs_2,], _coconut_typevar_C2_4]]:  # pyright: ignore[reportOverlappingOverload]  #108 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #108 (line in Coconut source)


    @T.overload  #112 (line in Coconut source)
    def __truediv__(  #113 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_3]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_3]]],  #114 (line in Coconut source)
        other: Api[_coconut_typevar_S2_5, _coconut_typevar_C2_5]  #115 (line in Coconut source)
        ) -> Api[T.Callable[[*_coconut_typevar_Ss_3,], _coconut_typevar_S2_5], T.Callable[[*_coconut_typevar_Cs_3,], _coconut_typevar_C2_5]]:  #116 (line in Coconut source)
        ...  #113 (line in Coconut source)


    @T.overload  #118 (line in Coconut source)
    def __truediv__(self, other: _coconut.typing.Union[str, Combinator[_None, _None]]) -> Combinator[_coconut_typevar_S_3, _coconut_typevar_C_3]:  #119 (line in Coconut source)
        ...  #119 (line in Coconut source)


    @T.overload  #121 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4]], _coconut_typevar_C_3], other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_2,]), _None]) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4], _coconut_typevar_A_2], _coconut_typevar_C_3]:  #122 (line in Coconut source)
        ...  #122 (line in Coconut source)


    @T.overload  #124 (line in Coconut source)
    def __truediv__(  #125 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4]]], other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_3,]), (_coconut.typing.Tuple[_coconut_typevar_B_0,])]  #126 (line in Coconut source)
        ) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5], _coconut_typevar_A_3], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4], _coconut_typevar_B_0]]:  #127 (line in Coconut source)
        ...  #125 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #129 (line in Coconut source)
        return (Under(_parts(self), other)  #131 (line in Coconut source)
            if (isinstance)(other, Api)  #132 (line in Coconut source)
            else Steps((*_parts(self), *_parts(other))))  #133 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #130 (line in Coconut source)

_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #137 (line in Coconut source)
if TYPE_CHECKING:  #137 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #137 (line in Coconut source)
        __match_args__ = ('parts',)  #137 (line in Coconut source)
        def __new__(cls, parts: 'T.Tuple[T.Any, ...]') -> 'Steps[_coconut.typing.Any, _coconut.typing.Any]':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def parts(self) -> 'T.Tuple[T.Any, ...]':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.NamedTuple("Steps", [("parts", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #137 (line in Coconut source)
        __slots__ = ()  #137 (line in Coconut source)
class Steps(_coconut_data_fields_Steps[_coconut_typevar_S_4, _coconut_typevar_C_4], Combinator[_coconut_typevar_S_4, _coconut_typevar_C_4], _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #137 (line in Coconut source)
    """Several parts of a route."""  #138 (line in Coconut source)


    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('parts',)  #137 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #137 (line in Coconut source)

if TYPE_CHECKING:  #141 (line in Coconut source)
    def _parts(path: T.Any) -> T.Tuple[T.Any, ...]:  #141 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #141 (line in Coconut source)

        if _coconut.isinstance(path, str):  #144 (line in Coconut source)
            _coconut_case_path_0 = path  #144 (line in Coconut source)
            return tuple((name for name in _coconut_case_path_0.split("/") if name))  #144 (line in Coconut source)
        if _coconut.isinstance(path, Steps):  #145 (line in Coconut source)
            parts = path.parts  #145 (line in Coconut source)
            return parts  #145 (line in Coconut source)
        return (path,)  #146 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_match_params('0 path', {"path": 'T.Any', "return": 'T.Tuple[T.Any, ...]'})  #141 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #141 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #144 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #144 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                path = _coconut_match_set_name_path  #144 (line in Coconut source)

                return tuple((name for name in path.split("/") if name))  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Steps):  #145 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_1, Steps, 'Steps', 1)  #145 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_2[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #145 (line in Coconut source)

                return parts  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #146 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_3  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                path = _coconut_match_set_name_path  #146 (line in Coconut source)

                return (path,)  #146 (line in Coconut source)



        if _coconut_match_check_0 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #149 (line in Coconut source)
if TYPE_CHECKING:  #149 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #149 (line in Coconut source)
        __match_args__ = ('mods', 'captureName', 'captureType')  #149 (line in Coconut source)
        def __new__(cls,  #149 (line in Coconut source)
            mods: 'Modifiers',  #150 (line in Coconut source)
            captureName: 'str',  #151 (line in Coconut source)
            captureType: 'T.Any') -> 'CaptureOf[_coconut.typing.Any, _coconut.typing.Any]':  #152 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def captureName(self) -> 'str':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def captureType(self) -> 'T.Any':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.NamedTuple("CaptureOf", [("mods", 'Modifiers'), ("captureName", 'str'), ("captureType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #149 (line in Coconut source)
        __slots__ = ()  #149 (line in Coconut source)
class CaptureOf(_coconut_data_fields_CaptureOf[_coconut_typevar_S_5, _coconut_typevar_C_5],  #149 (line in Coconut source)
    Combinator[_coconut_typevar_S_5, _coconut_typevar_C_5], _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #153 (line in Coconut source)
    """
    data Capture' mods sym a
    -- what a Capture is
    """  #157 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('mods', 'captureName', 'captureType')  #149 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        mods: Modifiers  #149 (line in Coconut source)
        captureName: str  #149 (line in Coconut source)
        captureType: T.Any  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, captureName, captureType,) = _coconut.data_field_getters(3)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    linkArgs = 1  #158 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'captureName', 'captureType'))  #158 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #161 (line in Coconut source)

def Capture(name: str, tp: TypeForm[_coconut_typevar_A_4]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_4,]), (_coconut.typing.Tuple[_coconut_typevar_A_4,])]:  #161 (line in Coconut source)
    """
    type Capture = Capture' '[] :: Symbol -> Type -> Type
    -- part of the path, by way of Web.HttpApiData: "users" / Capture("id", int)
    """  #165 (line in Coconut source)
    return CaptureOf([], name, tp)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture)  #161 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #169 (line in Coconut source)

def Capture_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required]])], name: str, tp: TypeForm[_coconut_typevar_A_5]) -> CaptureOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_5],]), (_coconut.typing.Tuple[_coconut_typevar_A_5,])]:  #169 (line in Coconut source)
    """
    data Capture' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- Capture_([Lenient], "id", int) is an Either, for a handler that wants to
    --  know about the ones that can't be parsed (which no other route gets)
    """  #174 (line in Coconut source)
    return CaptureOf(mods, name, tp)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #169 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #178 (line in Coconut source)
if TYPE_CHECKING:  #178 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #178 (line in Coconut source)
        __match_args__ = ('captureName', 'captureType')  #178 (line in Coconut source)
        def __new__(cls,  #178 (line in Coconut source)
            captureName: 'str',  #179 (line in Coconut source)
            captureType: 'TypeForm[_coconut_typevar_A_6]'):  #180 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #178 (line in Coconut source)
        @_coconut.property  #178 (line in Coconut source)
        def captureName(self) -> 'str':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
        @_coconut.property  #178 (line in Coconut source)
        def captureType(self) -> 'TypeForm[_coconut_typevar_A_6]':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.NamedTuple("CaptureAll", [("captureName", 'str'), ("captureType", 'TypeForm[_coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #178 (line in Coconut source)
        __slots__ = ()  #178 (line in Coconut source)
class CaptureAll(_coconut_data_fields_CaptureAll[_coconut_typevar_A_6],  #178 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_6]], T.Tuple[T.Sequence[_coconut_typevar_A_6]]], _coconut.typing.Generic[_coconut_typevar_A_6]):  #181 (line in Coconut source)
    """
    data CaptureAll (sym :: Symbol) (a :: Type)
    -- all of the rest of the path
    """  #185 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('captureName', 'captureType')  #178 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #178 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #178 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        captureName: str  #178 (line in Coconut source)
        captureType: TypeForm[_coconut_typevar_A_6]  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captureName, captureType,) = _coconut.data_field_getters(2)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    linkArgs = 1  #186 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captureName', 'captureType'))  #186 (line in Coconut source)

_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #189 (line in Coconut source)
if TYPE_CHECKING:  #189 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #189 (line in Coconut source)
        __match_args__ = ('mods', 'paramName', 'paramType')  #189 (line in Coconut source)
        def __new__(cls,  #189 (line in Coconut source)
            mods: 'Modifiers',  #190 (line in Coconut source)
            paramName: 'str',  #191 (line in Coconut source)
            paramType: 'T.Any') -> 'QueryParamOf[_coconut.typing.Any, _coconut.typing.Any]':  #192 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def paramName(self) -> 'str':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def paramType(self) -> 'T.Any':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.NamedTuple("QueryParamOf", [("mods", 'Modifiers'), ("paramName", 'str'), ("paramType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #189 (line in Coconut source)
        __slots__ = ()  #189 (line in Coconut source)
class QueryParamOf(_coconut_data_fields_QueryParamOf[_coconut_typevar_S_6, _coconut_typevar_C_6],  #189 (line in Coconut source)
    Combinator[_coconut_typevar_S_6, _coconut_typevar_C_6], _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #193 (line in Coconut source)
    """
    data QueryParam' mods sym a
    -- what a QueryParam is
    """  #197 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('mods', 'paramName', 'paramType')  #189 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        mods: Modifiers  #189 (line in Coconut source)
        paramName: str  #189 (line in Coconut source)
        paramType: T.Any  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, paramName, paramType,) = _coconut.data_field_getters(3)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
    linkArgs = 1  #198 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'paramName', 'paramType'))  #198 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #201 (line in Coconut source)

def QueryParam(name: str, tp: TypeForm[_coconut_typevar_A_7]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_7],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_7],])]:  #201 (line in Coconut source)
    """
    type QueryParam = QueryParam' '[Optional, Strict]
    -- ?name=value, or nothing if it isn't there
    """  #205 (line in Coconut source)
    return QueryParamOf([Optional, Strict], name, tp)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam)  #201 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #209 (line in Coconut source)

@T.overload  #209 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict]])], name: str, tp: TypeForm[_coconut_typevar_A_8]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],])]:  # pyright: ignore[reportOverlappingOverload]  #210 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #209 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #211 (line in Coconut source)

@T.overload  #211 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict]])], name: str, tp: TypeForm[_coconut_typevar_A_9]) -> QueryParamOf[(_coconut.typing.Tuple[_coconut_typevar_A_9,]), (_coconut.typing.Tuple[_coconut_typevar_A_9,])]:  #212 (line in Coconut source)
    ...  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #211 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #213 (line in Coconut source)

@T.overload  #213 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient]])], name: str, tp: TypeForm[_coconut_typevar_A_10]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_10]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_10],])]:  #214 (line in Coconut source)
    ...  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #213 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #215 (line in Coconut source)

@T.overload  #215 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient]])], name: str, tp: TypeForm[_coconut_typevar_A_11]) -> QueryParamOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_11],]), (_coconut.typing.Tuple[_coconut_typevar_A_11,])]:  #216 (line in Coconut source)
    ...  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #215 (line in Coconut source)


def QueryParam_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #219 (line in Coconut source)
    """
    data QueryParam' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- QueryParam_([Required], "page", int) is an int (see Servant.API.Modifiers)
    """  #223 (line in Coconut source)
    return QueryParamOf(mods, name, tp)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #219 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #227 (line in Coconut source)
if TYPE_CHECKING:  #227 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_12]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_12]):  #227 (line in Coconut source)
        __match_args__ = ('paramName', 'paramType')  #227 (line in Coconut source)
        def __new__(cls,  #227 (line in Coconut source)
            paramName: 'str',  #228 (line in Coconut source)
            paramType: 'TypeForm[_coconut_typevar_A_12]'):  #229 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #227 (line in Coconut source)
        @_coconut.property  #227 (line in Coconut source)
        def paramName(self) -> 'str':  #227 (line in Coconut source)
            raise _coconut.NotImplementedError()  #227 (line in Coconut source)
        @_coconut.property  #227 (line in Coconut source)
        def paramType(self) -> 'TypeForm[_coconut_typevar_A_12]':  #227 (line in Coconut source)
            raise _coconut.NotImplementedError()  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.NamedTuple("QueryParams", [("paramName", 'str'), ("paramType", 'TypeForm[_coconut_typevar_A_12]')]), _coconut.typing.Generic[_coconut_typevar_A_12]):  #227 (line in Coconut source)
        __slots__ = ()  #227 (line in Coconut source)
class QueryParams(_coconut_data_fields_QueryParams[_coconut_typevar_A_12],  #227 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_12]], T.Tuple[T.Sequence[_coconut_typevar_A_12]]], _coconut.typing.Generic[_coconut_typevar_A_12]):  #230 (line in Coconut source)
    """
    data QueryParams (sym :: Symbol) (a :: Type)
    -- all of ?name=value&name=value (or name[]=value)
    """  #234 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('paramName', 'paramType')  #227 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        paramName: str  #227 (line in Coconut source)
        paramType: TypeForm[_coconut_typevar_A_12]  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName, paramType,) = _coconut.data_field_getters(2)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)
    linkArgs = 1  #235 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName', 'paramType'))  #235 (line in Coconut source)

class QueryFlag(_coconut.typing.NamedTuple("QueryFlag", [("paramName", 'str')]), Combinator[T.Tuple[bool], T.Tuple[bool]]):  #238 (line in Coconut source)
    """
    data QueryFlag (sym :: Symbol)
    -- whether there's a ?name (without a value, or with "true" or "1")
    """  #242 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('paramName',)  #238 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #238 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #238 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        paramName: str  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName,) = _coconut.data_field_getters(1)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
    linkArgs = 1  #243 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName',))  #243 (line in Coconut source)

class QueryString(_coconut.collections.namedtuple("QueryString", ()), Combinator[T.Tuple[Query], T.Tuple[Query]]):  #246 (line in Coconut source)
    """
    data QueryString
    -- all of the query string, whatever is in it
    """  #250 (line in Coconut source)


    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ()  #246 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #246 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #246 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)

_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #253 (line in Coconut source)
if TYPE_CHECKING:  #253 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #253 (line in Coconut source)
        __match_args__ = ('mods', 'headerName', 'headerType')  #253 (line in Coconut source)
        def __new__(cls,  #253 (line in Coconut source)
            mods: 'Modifiers',  #254 (line in Coconut source)
            headerName: 'str',  #255 (line in Coconut source)
            headerType: 'T.Any') -> 'HeaderOf[_coconut.typing.Any, _coconut.typing.Any]':  #256 (line in Coconut source)
            raise _coconut.NotImplementedError()  #253 (line in Coconut source)
        @_coconut.property  #253 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #253 (line in Coconut source)
            raise _coconut.NotImplementedError()  #253 (line in Coconut source)
        @_coconut.property  #253 (line in Coconut source)
        def headerName(self) -> 'str':  #253 (line in Coconut source)
            raise _coconut.NotImplementedError()  #253 (line in Coconut source)
        @_coconut.property  #253 (line in Coconut source)
        def headerType(self) -> 'T.Any':  #253 (line in Coconut source)
            raise _coconut.NotImplementedError()  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.NamedTuple("HeaderOf", [("mods", 'Modifiers'), ("headerName", 'str'), ("headerType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #253 (line in Coconut source)
        __slots__ = ()  #253 (line in Coconut source)
class HeaderOf(_coconut_data_fields_HeaderOf[_coconut_typevar_S_7, _coconut_typevar_C_7],  #253 (line in Coconut source)
    Combinator[_coconut_typevar_S_7, _coconut_typevar_C_7], _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #257 (line in Coconut source)
    """
    data Header' mods sym a
    -- what a Header is
    """  #261 (line in Coconut source)


    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('mods', 'headerName', 'headerType')  #253 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #253 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #253 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        mods: Modifiers  #253 (line in Coconut source)
        headerName: str  #253 (line in Coconut source)
        headerType: T.Any  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, headerName, headerType,) = _coconut.data_field_getters(3)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'headerName', 'headerType'))  #253 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #264 (line in Coconut source)

def Header(name: str, tp: TypeForm[_coconut_typevar_A_13]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_13],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_13],])]:  #264 (line in Coconut source)
    """
    type Header = Header' '[Optional, Strict]
    -- a header of the request, or nothing if it isn't there
    """  #268 (line in Coconut source)
    return HeaderOf([Optional, Strict], name, tp)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header)  #264 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #272 (line in Coconut source)

@T.overload  #272 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict]])], name: str, tp: TypeForm[_coconut_typevar_A_14]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],])]:  # pyright: ignore[reportOverlappingOverload]  #273 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #272 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #274 (line in Coconut source)

@T.overload  #274 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict]])], name: str, tp: TypeForm[_coconut_typevar_A_15]) -> HeaderOf[(_coconut.typing.Tuple[_coconut_typevar_A_15,]), (_coconut.typing.Tuple[_coconut_typevar_A_15,])]:  #275 (line in Coconut source)
    ...  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #274 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #276 (line in Coconut source)

@T.overload  #276 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient]])], name: str, tp: TypeForm[_coconut_typevar_A_16]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_16]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_16],])]:  #277 (line in Coconut source)
    ...  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #276 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #278 (line in Coconut source)

@T.overload  #278 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient]])], name: str, tp: TypeForm[_coconut_typevar_A_17]) -> HeaderOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_17],]), (_coconut.typing.Tuple[_coconut_typevar_A_17,])]:  #279 (line in Coconut source)
    ...  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #278 (line in Coconut source)


def Header_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #282 (line in Coconut source)
    """
    data Header' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    """  #285 (line in Coconut source)
    return HeaderOf(mods, name, tp)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #282 (line in Coconut source)


class Host(_coconut.typing.NamedTuple("Host", [("hostName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #289 (line in Coconut source)
    """
    data Host (sym :: Symbol)
    -- only for requests to this host
    """  #293 (line in Coconut source)
    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ('hostName',)  #289 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #289 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #289 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        hostName: str  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hostName,) = _coconut.data_field_getters(1)  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)
    serverArgs = 0  #294 (line in Coconut source)
    clientArgs = 0  #295 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hostName',))  #295 (line in Coconut source)

_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #298 (line in Coconut source)
if TYPE_CHECKING:  #298 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.Tuple['Modifiers', 'ContentTypes', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #298 (line in Coconut source)
        __match_args__ = ('mods', 'contentTypes', 'bodyType')  #298 (line in Coconut source)
        def __new__(cls,  #298 (line in Coconut source)
            mods: 'Modifiers',  #299 (line in Coconut source)
            contentTypes: 'ContentTypes',  #300 (line in Coconut source)
            bodyType: 'T.Any') -> 'ReqBodyOf[_coconut.typing.Any, _coconut.typing.Any]':  #301 (line in Coconut source)
            raise _coconut.NotImplementedError()  #298 (line in Coconut source)
        @_coconut.property  #298 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #298 (line in Coconut source)
            raise _coconut.NotImplementedError()  #298 (line in Coconut source)
        @_coconut.property  #298 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #298 (line in Coconut source)
            raise _coconut.NotImplementedError()  #298 (line in Coconut source)
        @_coconut.property  #298 (line in Coconut source)
        def bodyType(self) -> 'T.Any':  #298 (line in Coconut source)
            raise _coconut.NotImplementedError()  #298 (line in Coconut source)
else:  #298 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.NamedTuple("ReqBodyOf", [("mods", 'Modifiers'), ("contentTypes", 'ContentTypes'), ("bodyType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #298 (line in Coconut source)
        __slots__ = ()  #298 (line in Coconut source)
class ReqBodyOf(_coconut_data_fields_ReqBodyOf[_coconut_typevar_S_8, _coconut_typevar_C_8],  #298 (line in Coconut source)
    Combinator[_coconut_typevar_S_8, _coconut_typevar_C_8], _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #302 (line in Coconut source)
    """
    data ReqBody' mods contentTypes a
    -- what a ReqBody is
    """  #306 (line in Coconut source)


    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ('mods', 'contentTypes', 'bodyType')  #298 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #298 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #298 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        mods: Modifiers  #298 (line in Coconut source)
        contentTypes: ContentTypes  #298 (line in Coconut source)
        bodyType: T.Any  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, contentTypes, bodyType,) = _coconut.data_field_getters(3)  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'contentTypes', 'bodyType'))  #298 (line in Coconut source)

if TYPE_CHECKING:  #309 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #309 (line in Coconut source)
    def ReqBody(ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_18]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_18,]), (_coconut.typing.Tuple[_coconut_typevar_A_18,])]:  #309 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #309 (line in Coconut source)

        return ReqBodyOf([Required, Strict], ctypes, tp)  #315 (line in Coconut source)


else:  #309 (line in Coconut source)
    @_coconut_match_params('0 ctypes, tp', {"ctypes": 'ContentTypes'})  #309 (line in Coconut source)
    def ReqBody(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #309 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #309 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #309 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #309 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #309 (line in Coconut source)
        if not _coconut_match_check_1:  #315 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #315 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #315 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_4  #315 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_1 = True  #315 (line in Coconut source)
            if _coconut_match_check_1:  #315 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #315 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #315 (line in Coconut source)

                return ReqBodyOf([Required, Strict], ctypes, tp)  #315 (line in Coconut source)



        if _coconut_match_check_1 is False:  #309 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ReqBody[A]:', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)




_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #318 (line in Coconut source)

def ReqBody_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required]])], ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_19]) -> ReqBodyOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_19],]), (_coconut.typing.Tuple[_coconut_typevar_A_19,])]:  #318 (line in Coconut source)
    """
    data ReqBody' (mods :: [Type]) (contentTypes :: [Type]) (a :: Type)
    -- ReqBody_([Lenient], [JSON], User) is an Either, for a handler that wants
    --  to know about the ones that can't be parsed
    """  #323 (line in Coconut source)
    return ReqBodyOf(mods, ctypes, tp)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #318 (line in Coconut source)


class RemoteHost(_coconut.collections.namedtuple("RemoteHost", ()), Combinator[T.Tuple[SockAddr], T.Tuple[()]]):  #327 (line in Coconut source)
    """
    data RemoteHost
    -- gives the handler the address that the request is from
    """  #331 (line in Coconut source)
    __slots__ = ()  #327 (line in Coconut source)
    _coconut_is_data = True  #327 (line in Coconut source)
    __match_args__ = ()  #327 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #327 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #327 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #327 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #327 (line in Coconut source)
    def __eq__(self, other):  #327 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #327 (line in Coconut source)
    def __hash__(self):  #327 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #327 (line in Coconut source)
    if not TYPE_CHECKING:  #327 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #327 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #327 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #327 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #327 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #327 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #327 (line in Coconut source)
    clientArgs = 0  #332 (line in Coconut source)


class IsSecure(_coconut.collections.namedtuple("IsSecure", ()), Combinator[T.Tuple[bool], T.Tuple[()]]):  #335 (line in Coconut source)
    """
    data IsSecure = Secure | NotSecure
    -- gives the handler whether the request came over HTTPS
    """  #339 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ()  #335 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #335 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #335 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)
    clientArgs = 0  #340 (line in Coconut source)


class HttpVersion(_coconut.collections.namedtuple("HttpVersion", ()), Combinator[T.Tuple[_HttpVersion], T.Tuple[()]]):  #343 (line in Coconut source)
    """
    data HttpVersion = HttpVersion {httpMajor :: Int, httpMinor :: Int}
    -- gives the handler the request's version of HTTP
    """  #347 (line in Coconut source)
    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ()  #343 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)
    clientArgs = 0  #348 (line in Coconut source)


class Vault(_coconut.collections.namedtuple("Vault", ()), Combinator[T.Tuple[_Vault.Vault], T.Tuple[()]]):  #351 (line in Coconut source)
    """
    type Vault = Vault RealWorld
    -- gives the handler what middleware has put in the request's vault
    """  #355 (line in Coconut source)
    __slots__ = ()  #351 (line in Coconut source)
    _coconut_is_data = True  #351 (line in Coconut source)
    __match_args__ = ()  #351 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #351 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #351 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #351 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #351 (line in Coconut source)
    def __eq__(self, other):  #351 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #351 (line in Coconut source)
    def __hash__(self):  #351 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #351 (line in Coconut source)
    if not TYPE_CHECKING:  #351 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #351 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #351 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #351 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #351 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #351 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #351 (line in Coconut source)
    clientArgs = 0  #356 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #359 (line in Coconut source)
if TYPE_CHECKING:  #359 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_20]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #359 (line in Coconut source)
        __match_args__ = ('resourceType',)  #359 (line in Coconut source)
        def __new__(cls, resourceType: 'TypeForm[_coconut_typevar_A_20]'):  #359 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #359 (line in Coconut source)
        @_coconut.property  #359 (line in Coconut source)
        def resourceType(self) -> 'TypeForm[_coconut_typevar_A_20]':  #359 (line in Coconut source)
            raise _coconut.NotImplementedError()  #359 (line in Coconut source)
else:  #359 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.NamedTuple("WithResource", [("resourceType", 'TypeForm[_coconut_typevar_A_20]')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #359 (line in Coconut source)
        __slots__ = ()  #359 (line in Coconut source)
class WithResource(_coconut_data_fields_WithResource[_coconut_typevar_A_20], Combinator[T.Tuple[_coconut_typevar_A_20], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_20]):  #359 (line in Coconut source)
    """
    data WithResource res
    -- gives the handler something from the Acquire in the context (see
    --  Resource, in Servant.Server), which is freed once it's done
    """  #364 (line in Coconut source)
    __slots__ = ()  #359 (line in Coconut source)
    _coconut_is_data = True  #359 (line in Coconut source)
    __match_args__ = ('resourceType',)  #359 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #359 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #359 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #359 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #359 (line in Coconut source)
    def __eq__(self, other):  #359 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #359 (line in Coconut source)
    def __hash__(self):  #359 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #359 (line in Coconut source)
    if not TYPE_CHECKING:  #359 (line in Coconut source)
        resourceType: TypeForm[_coconut_typevar_A_20]  #359 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #359 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #359 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #359 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #359 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #359 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resourceType,) = _coconut.data_field_getters(1)  #359 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #359 (line in Coconut source)
    clientArgs = 0  #365 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resourceType',))  #365 (line in Coconut source)

class Summary(_coconut.typing.NamedTuple("Summary", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #368 (line in Coconut source)
    """
    data Summary (sym :: Symbol)
    -- a few words on what a route is for
    """  #372 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ('description',)  #368 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #368 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #368 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        description: str  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)
    serverArgs = 0  #373 (line in Coconut source)
    clientArgs = 0  #374 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #374 (line in Coconut source)

class Description(_coconut.typing.NamedTuple("Description", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #377 (line in Coconut source)
    """
    data Description (sym :: Symbol)
    -- more words on what a route is for
    """  #381 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('description',)  #377 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #377 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #377 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        description: str  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    serverArgs = 0  #382 (line in Coconut source)
    clientArgs = 0  #383 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #383 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #386 (line in Coconut source)
if TYPE_CHECKING:  #386 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_21]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_21]):  #386 (line in Coconut source)
        __match_args__ = ('fragmentType',)  #386 (line in Coconut source)
        def __new__(cls, fragmentType: 'TypeForm[_coconut_typevar_A_21]'):  #386 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #386 (line in Coconut source)
        @_coconut.property  #386 (line in Coconut source)
        def fragmentType(self) -> 'TypeForm[_coconut_typevar_A_21]':  #386 (line in Coconut source)
            raise _coconut.NotImplementedError()  #386 (line in Coconut source)
else:  #386 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.NamedTuple("Fragment", [("fragmentType", 'TypeForm[_coconut_typevar_A_21]')]), _coconut.typing.Generic[_coconut_typevar_A_21]):  #386 (line in Coconut source)
        __slots__ = ()  #386 (line in Coconut source)
class Fragment(_coconut_data_fields_Fragment[_coconut_typevar_A_21], Combinator[T.Tuple[()], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_21]):  #386 (line in Coconut source)
    """
    data Fragment (a :: Type)
    -- what comes after the # in a link. (Browsers don't send it, so it's only
    --  an argument in Servant.Links.)
    """  #391 (line in Coconut source)
    __slots__ = ()  #386 (line in Coconut source)
    _coconut_is_data = True  #386 (line in Coconut source)
    __match_args__ = ('fragmentType',)  #386 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #386 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #386 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #386 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #386 (line in Coconut source)
    def __eq__(self, other):  #386 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #386 (line in Coconut source)
    def __hash__(self):  #386 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #386 (line in Coconut source)
    if not TYPE_CHECKING:  #386 (line in Coconut source)
        fragmentType: TypeForm[_coconut_typevar_A_21]  #386 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #386 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #386 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #386 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #386 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #386 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragmentType,) = _coconut.data_field_getters(1)  #386 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #386 (line in Coconut source)
    serverArgs = 0  #392 (line in Coconut source)
    clientArgs = 0  #393 (line in Coconut source)
    linkArgs = 1  #394 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragmentType',))  #394 (line in Coconut source)

class WithNamedContext(_coconut.typing.NamedTuple("WithNamedContext", [("contextName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #397 (line in Coconut source)
    """
    data WithNamedContext (name :: Symbol) (subContext :: [Type]) subApi
    -- WithNamedContext("admin") / api uses what's in the context's
    --  NamedContext("admin", ...) for the API
    """  #402 (line in Coconut source)
    __slots__ = ()  #397 (line in Coconut source)
    _coconut_is_data = True  #397 (line in Coconut source)
    __match_args__ = ('contextName',)  #397 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #397 (line in Coconut source)
    def __eq__(self, other):  #397 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #397 (line in Coconut source)
    def __hash__(self):  #397 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #397 (line in Coconut source)
    if not TYPE_CHECKING:  #397 (line in Coconut source)
        contextName: str  #397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #397 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #397 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contextName,) = _coconut.data_field_getters(1)  #397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #397 (line in Coconut source)
    serverArgs = 0  #403 (line in Coconut source)
    clientArgs = 0  #404 (line in Coconut source)


# Authentication:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contextName',))  #404 (line in Coconut source)

class BasicAuthData(_coconut.typing.NamedTuple("BasicAuthData", [("basicAuthUsername", 'bytes'), ("basicAuthPassword", 'bytes')])):  #410 (line in Coconut source)
    """
    data BasicAuthData = BasicAuthData {basicAuthUsername :: ByteString, basicAuthPassword :: ByteString}
    """  #413 (line in Coconut source)

    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ('basicAuthUsername', 'basicAuthPassword')  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        basicAuthUsername: bytes  #410 (line in Coconut source)
        basicAuthPassword: bytes  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (basicAuthUsername, basicAuthPassword,) = _coconut.data_field_getters(2)  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)

    def __repr__(self) -> str:  #415 (line in Coconut source)
        return f"BasicAuthData({self.basicAuthUsername!r}, <REDACTED>)"  #415 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('basicAuthUsername', 'basicAuthPassword'))  #415 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #418 (line in Coconut source)
if TYPE_CHECKING:  #418 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_22]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #418 (line in Coconut source)
        __match_args__ = ('realm', 'userType')  #418 (line in Coconut source)
        def __new__(cls,  #418 (line in Coconut source)
            realm: 'str',  #419 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_22]'):  #420 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #418 (line in Coconut source)
        @_coconut.property  #418 (line in Coconut source)
        def realm(self) -> 'str':  #418 (line in Coconut source)
            raise _coconut.NotImplementedError()  #418 (line in Coconut source)
        @_coconut.property  #418 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_22]':  #418 (line in Coconut source)
            raise _coconut.NotImplementedError()  #418 (line in Coconut source)
else:  #418 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.NamedTuple("BasicAuth", [("realm", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_22]')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #418 (line in Coconut source)
        __slots__ = ()  #418 (line in Coconut source)
class BasicAuth(_coconut_data_fields_BasicAuth[_coconut_typevar_A_22],  #418 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_22], T.Tuple[BasicAuthData]], _coconut.typing.Generic[_coconut_typevar_A_22]):  #421 (line in Coconut source)
    """
    data BasicAuth (realm :: Symbol) (userData :: Type)
    -- a name and password, that a BasicAuthCheck in the context turns into a
    --  user. A client has a BasicAuthData as its argument.
    """  #426 (line in Coconut source)


    __slots__ = ()  #418 (line in Coconut source)
    _coconut_is_data = True  #418 (line in Coconut source)
    __match_args__ = ('realm', 'userType')  #418 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #418 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #418 (line in Coconut source)
    def __eq__(self, other):  #418 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #418 (line in Coconut source)
    def __hash__(self):  #418 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #418 (line in Coconut source)
    if not TYPE_CHECKING:  #418 (line in Coconut source)
        realm: str  #418 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_22]  #418 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #418 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #418 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #418 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #418 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #418 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (realm, userType,) = _coconut.data_field_getters(2)  #418 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #418 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('realm', 'userType'))  #418 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #429 (line in Coconut source)
if TYPE_CHECKING:  #429 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.Tuple['_coconut_typevar_A_23', '_coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #429 (line in Coconut source)
        __match_args__ = ('authClientData', 'authenticate')  #429 (line in Coconut source)
        def __new__(cls, authClientData: '_coconut_typevar_A_23', authenticate: '_coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]'):  #429 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #429 (line in Coconut source)
        @_coconut.property  #429 (line in Coconut source)
        def authClientData(self) -> '_coconut_typevar_A_23':  #429 (line in Coconut source)
            raise _coconut.NotImplementedError()  #429 (line in Coconut source)
        @_coconut.property  #429 (line in Coconut source)
        def authenticate(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]':  #429 (line in Coconut source)
            raise _coconut.NotImplementedError()  #429 (line in Coconut source)
else:  #429 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.NamedTuple("AuthenticatedRequest", [("authClientData", '_coconut_typevar_A_23'), ("authenticate", '_coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #429 (line in Coconut source)
        __slots__ = ()  #429 (line in Coconut source)
class AuthenticatedRequest(_coconut_data_fields_AuthenticatedRequest[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #429 (line in Coconut source)
    """
    newtype AuthenticatedRequest a = AuthenticatedRequest {unAuthReq :: (AuthClientData a, AuthClientData a -> Request -> Request)}
    -- see mkAuthenticatedRequest
    """  #433 (line in Coconut source)


    __slots__ = ()  #429 (line in Coconut source)
    _coconut_is_data = True  #429 (line in Coconut source)
    __match_args__ = ('authClientData', 'authenticate')  #429 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #429 (line in Coconut source)
    def __eq__(self, other):  #429 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #429 (line in Coconut source)
    def __hash__(self):  #429 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #429 (line in Coconut source)
    if not TYPE_CHECKING:  #429 (line in Coconut source)
        authClientData: _coconut_typevar_A_23  #429 (line in Coconut source)
        authenticate: _coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]  #429 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #429 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #429 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #429 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #429 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #429 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authClientData, authenticate,) = _coconut.data_field_getters(2)  #429 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #429 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authClientData', 'authenticate'))  #429 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #436 (line in Coconut source)
if TYPE_CHECKING:  #436 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_24]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_24]):  #436 (line in Coconut source)
        __match_args__ = ('tag', 'userType')  #436 (line in Coconut source)
        def __new__(cls,  #436 (line in Coconut source)
            tag: 'str',  #437 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_24]'):  #438 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #436 (line in Coconut source)
        @_coconut.property  #436 (line in Coconut source)
        def tag(self) -> 'str':  #436 (line in Coconut source)
            raise _coconut.NotImplementedError()  #436 (line in Coconut source)
        @_coconut.property  #436 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_24]':  #436 (line in Coconut source)
            raise _coconut.NotImplementedError()  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.NamedTuple("AuthProtect", [("tag", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_24]')]), _coconut.typing.Generic[_coconut_typevar_A_24]):  #436 (line in Coconut source)
        __slots__ = ()  #436 (line in Coconut source)
class AuthProtect(_coconut_data_fields_AuthProtect[_coconut_typevar_A_24],  #436 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_24], T.Tuple[AuthenticatedRequest[T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_24]):  #439 (line in Coconut source)
    """
    data AuthProtect (tag :: k)
    -- any other way to turn a request into a user, by an AuthHandler in the
    --  context. A client has an AuthenticatedRequest as its argument.
    """  #444 (line in Coconut source)


# Endpoints:


    __slots__ = ()  #436 (line in Coconut source)
    _coconut_is_data = True  #436 (line in Coconut source)
    __match_args__ = ('tag', 'userType')  #436 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #436 (line in Coconut source)
    def __eq__(self, other):  #436 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #436 (line in Coconut source)
    def __hash__(self):  #436 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #436 (line in Coconut source)
    if not TYPE_CHECKING:  #436 (line in Coconut source)
        tag: str  #436 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_24]  #436 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #436 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #436 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #436 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #436 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #436 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, userType,) = _coconut.data_field_getters(2)  #436 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #436 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'userType'))  #436 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #450 (line in Coconut source)
if TYPE_CHECKING:  #450 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.Tuple['StdMethod', 'int', 'ContentTypes', 'TypeForm[_coconut_typevar_A_25]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_25]):  #450 (line in Coconut source)
        __match_args__ = ('method', 'status', 'contentTypes', 'result')  #450 (line in Coconut source)
        def __new__(cls,  #450 (line in Coconut source)
            method: 'StdMethod',  #451 (line in Coconut source)
            status: 'int',  #452 (line in Coconut source)
            contentTypes: 'ContentTypes',  #453 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_25]'):  #454 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #450 (line in Coconut source)
        @_coconut.property  #450 (line in Coconut source)
        def method(self) -> 'StdMethod':  #450 (line in Coconut source)
            raise _coconut.NotImplementedError()  #450 (line in Coconut source)
        @_coconut.property  #450 (line in Coconut source)
        def status(self) -> 'int':  #450 (line in Coconut source)
            raise _coconut.NotImplementedError()  #450 (line in Coconut source)
        @_coconut.property  #450 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #450 (line in Coconut source)
            raise _coconut.NotImplementedError()  #450 (line in Coconut source)
        @_coconut.property  #450 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_25]':  #450 (line in Coconut source)
            raise _coconut.NotImplementedError()  #450 (line in Coconut source)
else:  #450 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.NamedTuple("Verb", [("method", 'StdMethod'), ("status", 'int'), ("contentTypes", 'ContentTypes'), ("result", 'TypeForm[_coconut_typevar_A_25]')]), _coconut.typing.Generic[_coconut_typevar_A_25]):  #450 (line in Coconut source)
        __slots__ = ()  #450 (line in Coconut source)
class Verb(_coconut_data_fields_Verb[_coconut_typevar_A_25],  #450 (line in Coconut source)
    Endpoint[_coconut_typevar_A_25], _coconut.typing.Generic[_coconut_typevar_A_25]):  #455 (line in Coconut source)
    """
    data Verb (method :: k1) (statusCode :: Nat) (contentTypes :: [Type]) (a :: Type)
    -- Get([JSON], User) is Verb(GET(), 200, [JSON], User)
    """  #459 (line in Coconut source)


    __slots__ = ()  #450 (line in Coconut source)
    _coconut_is_data = True  #450 (line in Coconut source)
    __match_args__ = ('method', 'status', 'contentTypes', 'result')  #450 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #450 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #450 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #450 (line in Coconut source)
    def __eq__(self, other):  #450 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #450 (line in Coconut source)
    def __hash__(self):  #450 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #450 (line in Coconut source)
    if not TYPE_CHECKING:  #450 (line in Coconut source)
        method: StdMethod  #450 (line in Coconut source)
        status: int  #450 (line in Coconut source)
        contentTypes: ContentTypes  #450 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_25]  #450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #450 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, contentTypes, result,) = _coconut.data_field_getters(4)  #450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #450 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'contentTypes', 'result'))  #450 (line in Coconut source)

_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #468 (line in Coconut source)
class VerbOf(_coconut.typing.NamedTuple("VerbOf", [("method", 'StdMethod'), ("status", 'int')])):  #462 (line in Coconut source)
    """
    What makes a Verb with this method and status: Get([JSON], User). The type
    can be WithHeaders([...], User), and NoContent if there isn't anything.
    """  #466 (line in Coconut source)

    __slots__ = ()  #462 (line in Coconut source)
    _coconut_is_data = True  #462 (line in Coconut source)
    __match_args__ = ('method', 'status')  #462 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #462 (line in Coconut source)
    def __eq__(self, other):  #462 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #462 (line in Coconut source)
    def __hash__(self):  #462 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #462 (line in Coconut source)
    if not TYPE_CHECKING:  #462 (line in Coconut source)
        method: StdMethod  #462 (line in Coconut source)
        status: int  #462 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #462 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #462 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #462 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #462 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #462 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status,) = _coconut.data_field_getters(2)  #462 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #462 (line in Coconut source)

    if TYPE_CHECKING:  #468 (line in Coconut source)
        @_coconut.typing.overload  #468 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: TypeForm[_coconut_typevar_A_26]) -> Verb[_coconut_typevar_A_26]:  #468 (line in Coconut source)

            return Verb(  #472 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #473 (line in Coconut source)


#: type Get = Verb 'GET 200
        @_coconut.typing.overload  #468 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: T.Any) -> Verb[T.Any]:  #468 (line in Coconut source)

            return Verb(  #472 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #473 (line in Coconut source)



        def __call__(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #468 (line in Coconut source)
    else:  #468 (line in Coconut source)
        @_coconut_match_params('0 self, contentTypes, result')  #468 (line in Coconut source)
        def __call__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #468 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #468 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #468 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
            if not _coconut_match_check_2:  #472 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("contentTypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #472 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contentTypes")  #472 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #472 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #472 (line in Coconut source)
                    _coconut_match_set_name_contentTypes = _coconut_match_temp_7  #472 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_2 = True  #472 (line in Coconut source)
                if _coconut_match_check_2:  #472 (line in Coconut source)
                    self = _coconut_match_set_name_self  #472 (line in Coconut source)
                    contentTypes = _coconut_match_set_name_contentTypes  #472 (line in Coconut source)
                    result = _coconut_match_set_name_result  #472 (line in Coconut source)

                    return Verb(  #472 (line in Coconut source)
                        self.method, self.status, contentTypes, result)  #473 (line in Coconut source)




            if _coconut_match_check_2 is False:  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __call__[A]:', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status'))  #472 (line in Coconut source)

Get = VerbOf(GET(), 200)  #478 (line in Coconut source)
#: type Post = Verb 'POST 200
Post = VerbOf(POST(), 200)  #480 (line in Coconut source)
#: type Put = Verb 'PUT 200
Put = VerbOf(PUT(), 200)  #482 (line in Coconut source)
#: type Delete = Verb 'DELETE 200
Delete = VerbOf(DELETE(), 200)  #484 (line in Coconut source)
#: type Patch = Verb 'PATCH 200
Patch = VerbOf(PATCH(), 200)  #486 (line in Coconut source)
#: type PostCreated = Verb 'POST 201
PostCreated = VerbOf(POST(), 201)  #488 (line in Coconut source)
#: type PutCreated = Verb 'PUT 201
PutCreated = VerbOf(PUT(), 201)  #490 (line in Coconut source)
#: type GetAccepted = Verb 'GET 202
GetAccepted = VerbOf(GET(), 202)  #492 (line in Coconut source)
#: type PostAccepted = Verb 'POST 202
PostAccepted = VerbOf(POST(), 202)  #494 (line in Coconut source)
#: type DeleteAccepted = Verb 'DELETE 202
DeleteAccepted = VerbOf(DELETE(), 202)  #496 (line in Coconut source)
#: type PatchAccepted = Verb 'PATCH 202
PatchAccepted = VerbOf(PATCH(), 202)  #498 (line in Coconut source)
#: type PutAccepted = Verb 'PUT 202
PutAccepted = VerbOf(PUT(), 202)  #500 (line in Coconut source)
#: type GetNonAuthoritative = Verb 'GET 203
GetNonAuthoritative = VerbOf(GET(), 203)  #502 (line in Coconut source)
#: type PostNonAuthoritative = Verb 'POST 203
PostNonAuthoritative = VerbOf(POST(), 203)  #504 (line in Coconut source)
#: type DeleteNonAuthoritative = Verb 'DELETE 203
DeleteNonAuthoritative = VerbOf(DELETE(), 203)  #506 (line in Coconut source)
#: type PatchNonAuthoritative = Verb 'PATCH 203
PatchNonAuthoritative = VerbOf(PATCH(), 203)  #508 (line in Coconut source)
#: type PutNonAuthoritative = Verb 'PUT 203
PutNonAuthoritative = VerbOf(PUT(), 203)  #510 (line in Coconut source)
#: type GetResetContent = Verb 'GET 205
GetResetContent = VerbOf(GET(), 205)  #512 (line in Coconut source)
#: type PostResetContent = Verb 'POST 205
PostResetContent = VerbOf(POST(), 205)  #514 (line in Coconut source)
#: type GetPartialContent = Verb 'GET 206
GetPartialContent = VerbOf(GET(), 206)  #516 (line in Coconut source)


class NoContentVerb(_coconut.typing.NamedTuple("NoContentVerb", [("method", 'StdMethod')]), Endpoint[NoContent]):  #519 (line in Coconut source)
    """
    data NoContentVerb (method :: k1)
    -- a status of 204, and no body, whatever the request accepts
    """  #523 (line in Coconut source)


#: type GetNoContent = NoContentVerb 'GET
    __slots__ = ()  #519 (line in Coconut source)
    _coconut_is_data = True  #519 (line in Coconut source)
    __match_args__ = ('method',)  #519 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #519 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #519 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #519 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #519 (line in Coconut source)
    def __eq__(self, other):  #519 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #519 (line in Coconut source)
    def __hash__(self):  #519 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #519 (line in Coconut source)
    if not TYPE_CHECKING:  #519 (line in Coconut source)
        method: StdMethod  #519 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #519 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #519 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #519 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #519 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #519 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #519 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #519 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #519 (line in Coconut source)

GetNoContent = NoContentVerb(GET())  #527 (line in Coconut source)
#: type PostNoContent = NoContentVerb 'POST
PostNoContent = NoContentVerb(POST())  #529 (line in Coconut source)
#: type DeleteNoContent = NoContentVerb 'DELETE
DeleteNoContent = NoContentVerb(DELETE())  #531 (line in Coconut source)
#: type PatchNoContent = NoContentVerb 'PATCH
PatchNoContent = NoContentVerb(PATCH())  #533 (line in Coconut source)
#: type PutNoContent = NoContentVerb 'PUT
PutNoContent = NoContentVerb(PUT())  #535 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #538 (line in Coconut source)
if TYPE_CHECKING:  #538 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.Tuple['int', '_coconut_typevar_A_27'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #538 (line in Coconut source)
        __match_args__ = ('status', 'result')  #538 (line in Coconut source)
        def __new__(cls, status: 'int', result: '_coconut_typevar_A_27'):  #538 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #538 (line in Coconut source)
        @_coconut.property  #538 (line in Coconut source)
        def status(self) -> 'int':  #538 (line in Coconut source)
            raise _coconut.NotImplementedError()  #538 (line in Coconut source)
        @_coconut.property  #538 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_27':  #538 (line in Coconut source)
            raise _coconut.NotImplementedError()  #538 (line in Coconut source)
else:  #538 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.NamedTuple("WithStatus", [("status", 'int'), ("result", '_coconut_typevar_A_27')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #538 (line in Coconut source)
        __slots__ = ()  #538 (line in Coconut source)
class WithStatus(_coconut_data_fields_WithStatus[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #538 (line in Coconut source)
    """
    newtype WithStatus (k :: Nat) a = WithStatus a
    -- a UVerb's result: one of its statuses, and a value of that one's type
    """  #542 (line in Coconut source)


    __slots__ = ()  #538 (line in Coconut source)
    _coconut_is_data = True  #538 (line in Coconut source)
    __match_args__ = ('status', 'result')  #538 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #538 (line in Coconut source)
    def __eq__(self, other):  #538 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #538 (line in Coconut source)
    def __hash__(self):  #538 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #538 (line in Coconut source)
    if not TYPE_CHECKING:  #538 (line in Coconut source)
        status: int  #538 (line in Coconut source)
        result: _coconut_typevar_A_27  #538 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #538 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #538 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #538 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #538 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #538 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, result,) = _coconut.data_field_getters(2)  #538 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #538 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'result'))  #538 (line in Coconut source)

class UVerb(_coconut.typing.NamedTuple("UVerb", [("method", 'StdMethod'), ("contentTypes", 'ContentTypes'), ("results", 'T.Mapping[int, T.Any]')]),  #545 (line in Coconut source)
    Endpoint[WithStatus[T.Any]]):  #549 (line in Coconut source)
    """
    data UVerb (method :: StdMethod) (contentTypes :: [Type]) (as :: [Type])
    -- results of several types, one for each status:
    --  UVerb(GET(), [JSON], {200: User, 303: WithHeaders([...], NoContent), 404: str}),
    --  whose handler ends with WithStatus(200, user)
    """  #555 (line in Coconut source)


    __slots__ = ()  #545 (line in Coconut source)
    _coconut_is_data = True  #545 (line in Coconut source)
    __match_args__ = ('method', 'contentTypes', 'results')  #545 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #545 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #545 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #545 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #545 (line in Coconut source)
    def __eq__(self, other):  #545 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #545 (line in Coconut source)
    def __hash__(self):  #545 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #545 (line in Coconut source)
    if not TYPE_CHECKING:  #545 (line in Coconut source)
        method: StdMethod  #545 (line in Coconut source)
        contentTypes: ContentTypes  #545 (line in Coconut source)
        results: T.Mapping[int, T.Any]  #545 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #545 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #545 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #545 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #545 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #545 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, contentTypes, results,) = _coconut.data_field_getters(3)  #545 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #545 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'contentTypes', 'results'))  #545 (line in Coconut source)

class Raw(_coconut.collections.namedtuple("Raw", ()), Api[Application, T.Callable[[T.Any,], ClientM[Response[bytes]]]]):  #558 (line in Coconut source)
    """
    data Raw
    -- any application of Network.Wai. The path that it's given is what's left
    --  of it. A client has the method as an argument.
    """  #563 (line in Coconut source)


    __slots__ = ()  #558 (line in Coconut source)
    _coconut_is_data = True  #558 (line in Coconut source)
    __match_args__ = ()  #558 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #558 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #558 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #558 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #558 (line in Coconut source)
    def __eq__(self, other):  #558 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #558 (line in Coconut source)
    def __hash__(self):  #558 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #558 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #558 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #558 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #558 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #558 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #558 (line in Coconut source)

class EmptyAPI(_coconut.collections.namedtuple("EmptyAPI", ()), Api[T.Any, T.Any]):  #566 (line in Coconut source)
    """
    data EmptyAPI = EmptyAPI
    -- an API that there isn't anything in
    """  #570 (line in Coconut source)


    __slots__ = ()  #566 (line in Coconut source)
    _coconut_is_data = True  #566 (line in Coconut source)
    __match_args__ = ()  #566 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #566 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #566 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #566 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #566 (line in Coconut source)
    def __eq__(self, other):  #566 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #566 (line in Coconut source)
    def __hash__(self):  #566 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #566 (line in Coconut source)
    if not TYPE_CHECKING:  #566 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #566 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #566 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #566 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #566 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #566 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #566 (line in Coconut source)

class NamedRoutes(_coconut.typing.NamedTuple("NamedRoutes", [("routes", 'T.Any')]), Api[T.Any, T.Any]):  #573 (line in Coconut source)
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
    """  #590 (line in Coconut source)

    __slots__ = ()  #573 (line in Coconut source)
    _coconut_is_data = True  #573 (line in Coconut source)
    __match_args__ = ('routes',)  #573 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #573 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #573 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #573 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #573 (line in Coconut source)
    def __eq__(self, other):  #573 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #573 (line in Coconut source)
    def __hash__(self):  #573 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #573 (line in Coconut source)
    if not TYPE_CHECKING:  #573 (line in Coconut source)
        routes: T.Any  #573 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #573 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #573 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #573 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #573 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #573 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (routes,) = _coconut.data_field_getters(1)  #573 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #573 (line in Coconut source)

    def named(self) -> T.Dict[str, Api[T.Any, T.Any]]:  #592 (line in Coconut source)
        """The routes, by name, in the order that they were written in."""  #593 (line in Coconut source)
        return {name: x for name, x in vars(self.routes).items() if (isinstance)(x, Api)}  #594 (line in Coconut source)


# Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('routes',))  #594 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #600 (line in Coconut source)
if TYPE_CHECKING:  #600 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.Tuple['StdMethod', 'int', 'T.Any', 'T.Type[Accept]', 'TypeForm[_coconut_typevar_A_28]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #600 (line in Coconut source)
        __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #600 (line in Coconut source)
        def __new__(cls,  #600 (line in Coconut source)
            method: 'StdMethod',  #601 (line in Coconut source)
            status: 'int',  #602 (line in Coconut source)
            framing: 'T.Any',  #603 (line in Coconut source)
            contentType: 'T.Type[Accept]',  #604 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_28]'):  #605 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #600 (line in Coconut source)
        @_coconut.property  #600 (line in Coconut source)
        def method(self) -> 'StdMethod':  #600 (line in Coconut source)
            raise _coconut.NotImplementedError()  #600 (line in Coconut source)
        @_coconut.property  #600 (line in Coconut source)
        def status(self) -> 'int':  #600 (line in Coconut source)
            raise _coconut.NotImplementedError()  #600 (line in Coconut source)
        @_coconut.property  #600 (line in Coconut source)
        def framing(self) -> 'T.Any':  #600 (line in Coconut source)
            raise _coconut.NotImplementedError()  #600 (line in Coconut source)
        @_coconut.property  #600 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #600 (line in Coconut source)
            raise _coconut.NotImplementedError()  #600 (line in Coconut source)
        @_coconut.property  #600 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_28]':  #600 (line in Coconut source)
            raise _coconut.NotImplementedError()  #600 (line in Coconut source)
else:  #600 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.NamedTuple("StreamOf", [("method", 'StdMethod'), ("status", 'int'), ("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("result", 'TypeForm[_coconut_typevar_A_28]')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #600 (line in Coconut source)
        __slots__ = ()  #600 (line in Coconut source)
class StreamOf(_coconut_data_fields_StreamOf[_coconut_typevar_A_28],  #600 (line in Coconut source)
    Endpoint[ConduitT[T.Any, _coconut_typevar_A_28, T.Any]], _coconut.typing.Generic[_coconut_typevar_A_28]):  #606 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    """  #609 (line in Coconut source)


    __slots__ = ()  #600 (line in Coconut source)
    _coconut_is_data = True  #600 (line in Coconut source)
    __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #600 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #600 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #600 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #600 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #600 (line in Coconut source)
    def __eq__(self, other):  #600 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #600 (line in Coconut source)
    def __hash__(self):  #600 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #600 (line in Coconut source)
    if not TYPE_CHECKING:  #600 (line in Coconut source)
        method: StdMethod  #600 (line in Coconut source)
        status: int  #600 (line in Coconut source)
        framing: T.Any  #600 (line in Coconut source)
        contentType: T.Type[Accept]  #600 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_28]  #600 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #600 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #600 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #600 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #600 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #600 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, framing, contentType, result,) = _coconut.data_field_getters(5)  #600 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #600 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'framing', 'contentType', 'result'))  #600 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #612 (line in Coconut source)

def Stream(  #612 (line in Coconut source)
    method: StdMethod,  #613 (line in Coconut source)
    status: int,  #614 (line in Coconut source)
    framing: T.Any,  #615 (line in Coconut source)
    contentType: T.Type[Accept],  #616 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_29]  #617 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_29]:  #618 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    -- values that are sent as they're made, by a conduit (or from any iterable):
    --  see Servant.API.Stream
    """  #623 (line in Coconut source)
    return StreamOf(method, status, framing, contentType, tp)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Stream)  #612 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #627 (line in Coconut source)

def StreamGet(  #627 (line in Coconut source)
    framing: T.Any,  #628 (line in Coconut source)
    contentType: T.Type[Accept],  #629 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_30]  #630 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_30]:  #631 (line in Coconut source)
    """
    type StreamGet = Stream 'GET 200
    -- StreamGet(NewlineFraming, JSON, User)
    """  #635 (line in Coconut source)
    return StreamOf(GET(), 200, framing, contentType, tp)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamGet)  #627 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #639 (line in Coconut source)

def StreamPost(  #639 (line in Coconut source)
    framing: T.Any,  #640 (line in Coconut source)
    contentType: T.Type[Accept],  #641 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_31]  #642 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_31]:  #643 (line in Coconut source)
    """
    type StreamPost = Stream 'POST 200
    """  #646 (line in Coconut source)
    return StreamOf(POST(), 200, framing, contentType, tp)  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamPost)  #639 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #650 (line in Coconut source)
if TYPE_CHECKING:  #650 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.Tuple['T.Any', 'T.Type[Accept]', 'T.Type[_coconut_typevar_A_32]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_32]):  #650 (line in Coconut source)
        __match_args__ = ('framing', 'contentType', 'bodyType')  #650 (line in Coconut source)
        def __new__(cls, framing: 'T.Any', contentType: 'T.Type[Accept]', bodyType: 'T.Type[_coconut_typevar_A_32]'):  #650 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #650 (line in Coconut source)
        @_coconut.property  #650 (line in Coconut source)
        def framing(self) -> 'T.Any':  #650 (line in Coconut source)
            raise _coconut.NotImplementedError()  #650 (line in Coconut source)
        @_coconut.property  #650 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #650 (line in Coconut source)
            raise _coconut.NotImplementedError()  #650 (line in Coconut source)
        @_coconut.property  #650 (line in Coconut source)
        def bodyType(self) -> 'T.Type[_coconut_typevar_A_32]':  #650 (line in Coconut source)
            raise _coconut.NotImplementedError()  #650 (line in Coconut source)
else:  #650 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.NamedTuple("StreamBody", [("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("bodyType", 'T.Type[_coconut_typevar_A_32]')]), _coconut.typing.Generic[_coconut_typevar_A_32]):  #650 (line in Coconut source)
        __slots__ = ()  #650 (line in Coconut source)
class StreamBody(_coconut_data_fields_StreamBody[_coconut_typevar_A_32], Combinator[  #650 (line in Coconut source)
    T.Tuple[ConduitT[T.Any, _coconut_typevar_A_32, T.Any]], T.Tuple[ConduitT[T.Any, _coconut_typevar_A_32, T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_32]):  #651 (line in Coconut source)
    """
    data StreamBody' (mods :: [Type]) (framing :: Type) (contentType :: Type) (a :: Type)
    -- a body that's read as it arrives, which is a conduit
    """  #656 (line in Coconut source)


# What there is in an API:


    __slots__ = ()  #650 (line in Coconut source)
    _coconut_is_data = True  #650 (line in Coconut source)
    __match_args__ = ('framing', 'contentType', 'bodyType')  #650 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #650 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #650 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #650 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #650 (line in Coconut source)
    def __eq__(self, other):  #650 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #650 (line in Coconut source)
    def __hash__(self):  #650 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #650 (line in Coconut source)
    if not TYPE_CHECKING:  #650 (line in Coconut source)
        framing: T.Any  #650 (line in Coconut source)
        contentType: T.Type[Accept]  #650 (line in Coconut source)
        bodyType: T.Type[_coconut_typevar_A_32]  #650 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #650 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #650 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #650 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #650 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #650 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (framing, contentType, bodyType,) = _coconut.data_field_getters(3)  #650 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #650 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('framing', 'contentType', 'bodyType'))  #650 (line in Coconut source)

class Route(_coconut.typing.NamedTuple("Route", [("parts", 'T.Tuple[T.Any, ...]'), ("endpoint", 'Api[T.Any, T.Any]'), ("handle", '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]')])):  #662 (line in Coconut source)
    """
    One way through an API: what there is along it, what's at the end, and how
    to find what handles it in the API's server, given all of its arguments.
    """  #670 (line in Coconut source)


    __slots__ = ()  #662 (line in Coconut source)
    _coconut_is_data = True  #662 (line in Coconut source)
    __match_args__ = ('parts', 'endpoint', 'handle')  #662 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #662 (line in Coconut source)
    def __eq__(self, other):  #662 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #662 (line in Coconut source)
    def __hash__(self):  #662 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #662 (line in Coconut source)
    if not TYPE_CHECKING:  #662 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #662 (line in Coconut source)
        endpoint: Api[T.Any, T.Any]  #662 (line in Coconut source)
        handle: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]  #662 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #662 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #662 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #662 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #662 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #662 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, endpoint, handle,) = _coconut.data_field_getters(3)  #662 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #662 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'endpoint', 'handle'))  #662 (line in Coconut source)

def countArgs(parts: T.Tuple[T.Any, ...], kind: str) -> int:  #673 (line in Coconut source)
    """
    How many arguments some parts have, of a kind that's "serverArgs",
    "clientArgs", or "linkArgs".
    """  #677 (line in Coconut source)
    return sum((0 if (isinstance)(part, str) else getattr(part, kind) for part in parts))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countArgs)  #673 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def _through(route: Route, choose: _coconut.typing.Callable[[T.Any], T.Any]) -> Route:  #681 (line in Coconut source)
    """A route of one of an API's parts, whose server is chosen from the whole one."""  #682 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(handle=lambda server, args: route.handle(choose(server), args))  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #681 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def _after_parts(parts: T.Tuple[T.Any, ...], n: int, route: Route) -> Route:  #686 (line in Coconut source)
    """A route that has n arguments before it, for some parts, which its server is a function of."""  #687 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(  #688 (line in Coconut source)
        parts=(*parts, *route.parts),  #689 (line in Coconut source)
        handle=lambda server, args: route.handle(  #690 (line in Coconut source)
            server(*args[:n]) if n else server, args[n:]))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_parts)  #686 (line in Coconut source)


if TYPE_CHECKING:  #696 (line in Coconut source)
    def routesOf(api: Api[T.Any, T.Any]) -> T.List[Route]:  #696 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #696 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #704 (line in Coconut source)
            apis = api.apis  #703 (line in Coconut source)
            return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #704 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #706 (line in Coconut source)
            _coconut_case_api_0 = api  #706 (line in Coconut source)
            return [  #707 (line in Coconut source)
                _through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #708 (line in Coconut source)
                for name, inner in _coconut_case_api_0.named().items()  #709 (line in Coconut source)
                for route in routesOf(inner)]  #710 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #712 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_0) and _coconut.bool():  #712 (line in Coconut source)
            _coconut_case_parts_0 = api.path  #713 (line in Coconut source)
            _coconut_case_end_0 = api.api  #713 (line in Coconut source)
            return [Route(_coconut_case_parts_0, _coconut_case_end_0, lambda server, args: server(*args)),]  #713 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #715 (line in Coconut source)
            _coconut_case_api_1 = _coconut_sentinel  #715 (line in Coconut source)
            _coconut_case_parts_1 = api.path  #716 (line in Coconut source)
            return [_after_parts(_coconut_case_parts_1, countArgs(_coconut_case_parts_1, "serverArgs"), route)  #716 (line in Coconut source)
                for route in routesOf(_coconut_case_api_1)]  #717 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #719 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_1):  #719 (line in Coconut source)
            _coconut_case_end_1 = api  #719 (line in Coconut source)
            return [Route((), _coconut_case_end_1, lambda server, _: server()),]  #719 (line in Coconut source)
        if _coconut.isinstance(api, EmptyAPI):  #720 (line in Coconut source)
            return []  #720 (line in Coconut source)
        _coconut_case_end_2 = api  #721 (line in Coconut source)
        return [Route((), _coconut_case_end_2, lambda server, _: server),]  #721 (line in Coconut source)


else:  #696 (line in Coconut source)
    @_coconut_match_params('0 api', {"api": 'Api[T.Any, T.Any]', "return": 'T.List[Route]'})  #696 (line in Coconut source)
    def routesOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #696 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #696 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #696 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #696 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #696 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #696 (line in Coconut source)
        if not _coconut_match_check_3:  #703 (line in Coconut source)
            if _coconut_match_args_len == 1:  #703 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #703 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Several):  #703 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Several, 'Several', 1)  #703 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #703 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_10[0]  #703 (line in Coconut source)
                        if not _coconut_match_kwargs:  #703 (line in Coconut source)
                            _coconut_match_check_3 = True  #703 (line in Coconut source)
            if _coconut_match_check_3:  #703 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #703 (line in Coconut source)

                return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #704 (line in Coconut source)

        if not _coconut_match_check_3:  #706 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #706 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)):  #706 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #706 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, NamedRoutes):  #706 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_11  #706 (line in Coconut source)
                    if not _coconut_match_kwargs:  #706 (line in Coconut source)
                        _coconut_match_check_3 = True  #706 (line in Coconut source)
            if _coconut_match_check_3:  #706 (line in Coconut source)
                api = _coconut_match_set_name_api  #706 (line in Coconut source)

                return [_through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #708 (line in Coconut source)
                    for name, inner in api.named().items()  #709 (line in Coconut source)
                    for route in routesOf(inner)]  #710 (line in Coconut source)

        if not _coconut_match_check_3:  #712 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #712 (line in Coconut source)
            if _coconut_match_args_len == 1:  #712 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #712 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Under):  #712 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Under, 'Under', 2)  #712 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #712 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_13[0]  #712 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_13[1], Endpoint):  #712 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_13[1]  #712 (line in Coconut source)
                            if not _coconut_match_kwargs:  #712 (line in Coconut source)
                                _coconut_match_check_3 = True  #712 (line in Coconut source)
            if _coconut_match_check_3:  #712 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #712 (line in Coconut source)
                end = _coconut_match_set_name_end  #712 (line in Coconut source)

                return [Route(parts, end, lambda server, args: server(*args)),]  #713 (line in Coconut source)

        if not _coconut_match_check_3:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #715 (line in Coconut source)
            if _coconut_match_args_len == 1:  #715 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #715 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Under):  #715 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Under, 'Under', 2)  #715 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #715 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_15[0]  #715 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_15[1]  #715 (line in Coconut source)
                        if not _coconut_match_kwargs:  #715 (line in Coconut source)
                            _coconut_match_check_3 = True  #715 (line in Coconut source)
            if _coconut_match_check_3:  #715 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #715 (line in Coconut source)
                api = _coconut_match_set_name_api  #715 (line in Coconut source)

                return [_after_parts(parts, countArgs(parts, "serverArgs"), route)  #716 (line in Coconut source)
                    for route in routesOf(api)]  #717 (line in Coconut source)

        if not _coconut_match_check_3:  #719 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #719 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #719 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #719 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Endpoint):  #719 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_16  #719 (line in Coconut source)
                    if not _coconut_match_kwargs:  #719 (line in Coconut source)
                        _coconut_match_check_3 = True  #719 (line in Coconut source)
            if _coconut_match_check_3:  #719 (line in Coconut source)
                end = _coconut_match_set_name_end  #719 (line in Coconut source)

                return [Route((), end, lambda server, _: server()),]  #719 (line in Coconut source)

        if not _coconut_match_check_3:  #720 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #720 (line in Coconut source)
            if _coconut_match_args_len == 1:  #720 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #720 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, EmptyAPI):  #720 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, EmptyAPI, 'EmptyAPI', 0)  #720 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #720 (line in Coconut source)
                        if not _coconut_match_kwargs:  #720 (line in Coconut source)
                            _coconut_match_check_3 = True  #720 (line in Coconut source)
            if _coconut_match_check_3:  #720 (line in Coconut source)

                return []  #720 (line in Coconut source)

        if not _coconut_match_check_3:  #721 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #721 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #721 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #721 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_19  #721 (line in Coconut source)
                if not _coconut_match_kwargs:  #721 (line in Coconut source)
                    _coconut_match_check_3 = True  #721 (line in Coconut source)
            if _coconut_match_check_3:  #721 (line in Coconut source)
                end = _coconut_match_set_name_end  #721 (line in Coconut source)

                return [Route((), end, lambda server, _: server),]  #721 (line in Coconut source)



        if _coconut_match_check_3 is False:  #696 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def routesOf:', _coconut_match_args, _coconut_match_kwargs)  #696 (line in Coconut source)




if TYPE_CHECKING:  #724 (line in Coconut source)
    @_coconut_tco  #724 (line in Coconut source)
    def eachRoute(api: Api[T.Any, T.Any], state: T.Any, kind: str, always: bool, supply: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any], finish: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #724 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #724 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #739 (line in Coconut source)
            apis = api.apis  #739 (line in Coconut source)
            return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #740 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #741 (line in Coconut source)
            _coconut_case_api_2 = api  #741 (line in Coconut source)
            return _types.SimpleNamespace(**{  #741 (line in Coconut source)
                name: eachRoute(inner, state, kind, always, supply, finish)  #742 (line in Coconut source)
                for name, inner in _coconut_case_api_2.named().items()})  #743 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #745 (line in Coconut source)
            parts = api.path  #745 (line in Coconut source)
            _coconut_case_api_3 = api.api  #745 (line in Coconut source)
            ends = (isinstance)(_coconut_case_api_3, Endpoint)  #746 (line in Coconut source)
            after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #747 (line in Coconut source)
            rest = lambda args: finish(_coconut_case_api_3, after(args)) if ends else eachRoute(  #748 (line in Coconut source)
                _coconut_case_api_3, after(args), kind, always, supply, finish)  #749 (line in Coconut source)
            return (  #751 (line in Coconut source)
                (lambda *args: rest(args))  #752 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always)  #753 (line in Coconut source)
                else rest(()))  #754 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #756 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_2):  #757 (line in Coconut source)
            _coconut_case_end_3 = api  #757 (line in Coconut source)
            return ((lambda: finish(_coconut_case_end_3, state)) if always else finish(_coconut_case_end_3, state))  #757 (line in Coconut source)
        _coconut_case_end_4 = api  #759 (line in Coconut source)
        return finish(_coconut_case_end_4, state)  #759 (line in Coconut source)


else:  #724 (line in Coconut source)
    @_coconut_tco  #724 (line in Coconut source)
    @_coconut_match_params('0 api, state, kind, always, supply, finish', {"api": 'Api[T.Any, T.Any]', "state": 'T.Any', "kind": 'str', "always": 'bool', "supply": '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any]', "finish": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "return": 'T.Any'})  #730 (line in Coconut source)
    def eachRoute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #724 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #724 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #724 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #724 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #724 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #724 (line in Coconut source)
        if not _coconut_match_check_4:  #739 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #739 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #739 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #739 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #739 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #739 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #739 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #739 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #739 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Several):  #739 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_20, Several, 'Several', 1)  #739 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_21  #739 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_22  #739 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_23  #739 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_24  #739 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_25  #739 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #739 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_26[0]  #739 (line in Coconut source)
                        if not _coconut_match_kwargs:  #739 (line in Coconut source)
                            _coconut_match_check_4 = True  #739 (line in Coconut source)
            if _coconut_match_check_4:  #739 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #739 (line in Coconut source)
                state = _coconut_match_set_name_state  #739 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #739 (line in Coconut source)
                always = _coconut_match_set_name_always  #739 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #739 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #739 (line in Coconut source)

                return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #740 (line in Coconut source)

        if not _coconut_match_check_4:  #741 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #741 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #741 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #741 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #741 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #741 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #741 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #741 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #741 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, NamedRoutes):  #741 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_27  #741 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_28  #741 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_29  #741 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_30  #741 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_31  #741 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_32  #741 (line in Coconut source)
                    if not _coconut_match_kwargs:  #741 (line in Coconut source)
                        _coconut_match_check_4 = True  #741 (line in Coconut source)
            if _coconut_match_check_4:  #741 (line in Coconut source)
                api = _coconut_match_set_name_api  #741 (line in Coconut source)
                state = _coconut_match_set_name_state  #741 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #741 (line in Coconut source)
                always = _coconut_match_set_name_always  #741 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #741 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #741 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #741 (line in Coconut source)
                    name: eachRoute(inner, state, kind, always, supply, finish)  #742 (line in Coconut source)
                    for name, inner in api.named().items()})  #743 (line in Coconut source)

        if not _coconut_match_check_4:  #745 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #745 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #745 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #745 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #745 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #745 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #745 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #745 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #745 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Under):  #745 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_33, Under, 'Under', 2)  #745 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_34  #745 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_35  #745 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_36  #745 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_37  #745 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_38  #745 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #745 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_39[0]  #745 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_39[1]  #745 (line in Coconut source)
                        if not _coconut_match_kwargs:  #745 (line in Coconut source)
                            _coconut_match_check_4 = True  #745 (line in Coconut source)
            if _coconut_match_check_4:  #745 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #745 (line in Coconut source)
                api = _coconut_match_set_name_api  #745 (line in Coconut source)
                state = _coconut_match_set_name_state  #745 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #745 (line in Coconut source)
                always = _coconut_match_set_name_always  #745 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #745 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #745 (line in Coconut source)

                ends = (isinstance)(api, Endpoint)  #746 (line in Coconut source)
                after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #747 (line in Coconut source)
                rest = lambda args: finish(api, after(args)) if ends else eachRoute(  #748 (line in Coconut source)
                    api, after(args), kind, always, supply, finish)  #749 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always):  #753 (line in Coconut source)
                    return (lambda *args: rest(args))  #752 (line in Coconut source)
                return _coconut_tail_call_of(rest)(())  #754 (line in Coconut source)

        if not _coconut_match_check_4:  #756 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #756 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ("always" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #756 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #756 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #756 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #756 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_args[3]  #756 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #756 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_40  #756 (line in Coconut source)
                    if not _coconut_match_kwargs:  #756 (line in Coconut source)
                        _coconut_match_check_4 = True  #756 (line in Coconut source)
            if _coconut_match_check_4:  #756 (line in Coconut source)
                end = _coconut_match_set_name_end  #756 (line in Coconut source)
                state = _coconut_match_set_name_state  #756 (line in Coconut source)
                always = _coconut_match_set_name_always  #756 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #756 (line in Coconut source)

                if always:  #757 (line in Coconut source)
                    return (lambda: finish(end, state))  #757 (line in Coconut source)
                return _coconut_tail_call_of(finish)(end, state)  #757 (line in Coconut source)

        if not _coconut_match_check_4:  #759 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #759 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #759 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #759 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #759 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #759 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_match_temp_41  #759 (line in Coconut source)
                if not _coconut_match_kwargs:  #759 (line in Coconut source)
                    _coconut_match_check_4 = True  #759 (line in Coconut source)
            if _coconut_match_check_4:  #759 (line in Coconut source)
                end = _coconut_match_set_name_end  #759 (line in Coconut source)
                state = _coconut_match_set_name_state  #759 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #759 (line in Coconut source)

                return _coconut_tail_call_of(finish)(end, state)  #759 (line in Coconut source)



        if _coconut_match_check_4 is False:  #724 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eachRoute:', _coconut_match_args, _coconut_match_kwargs)  #724 (line in Coconut source)




if TYPE_CHECKING:  #762 (line in Coconut source)
    @_coconut_tco  #762 (line in Coconut source)
    def hoistRoutes(api: Api[T.Any, T.Any], kind: str, nat: _coconut.typing.Callable[[T.Any], T.Any], handlers: T.Any) -> T.Any:  #762 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #762 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #773 (line in Coconut source)
            apis = api.apis  #773 (line in Coconut source)
            return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #774 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #775 (line in Coconut source)
            _coconut_case_api_4 = api  #775 (line in Coconut source)
            return _types.SimpleNamespace(**{  #775 (line in Coconut source)
                name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #776 (line in Coconut source)
                for name, inner in _coconut_case_api_4.named().items()})  #777 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #779 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_3) and _coconut.bool():  #780 (line in Coconut source)
            _coconut_case_handler_0 = handlers  #784 (line in Coconut source)
            return lambda *args: nat(_coconut_case_handler_0(*args))  #784 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #785 (line in Coconut source)
            _coconut_case_api_5 = _coconut_sentinel  #785 (line in Coconut source)
            parts = api.path  #785 (line in Coconut source)
            go = _coconut_partial(hoistRoutes, _coconut_case_api_5, kind, nat)  #786 (line in Coconut source)
            return (lambda *args: go(handlers(*args))) if countArgs(parts, kind) else go(handlers)  #787 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #788 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_4):  #788 (line in Coconut source)
            _coconut_case_handler_1 = handlers  #788 (line in Coconut source)
            return lambda: nat(_coconut_case_handler_1())  #788 (line in Coconut source)
        _coconut_case_item_0 = api  #789 (line in Coconut source)
        if kind == "clientArgs" and _coconut.bool():  #789 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Raw)  #789 (line in Coconut source)
            _coconut_case_handler_2 = handlers  #789 (line in Coconut source)
            return lambda method: nat(_coconut_case_handler_2(method))  #789 (line in Coconut source)
        _coconut_case_handler_3 = handlers  #790 (line in Coconut source)
        return _coconut_case_handler_3  #790 (line in Coconut source)


else:  #762 (line in Coconut source)
    @_coconut_tco  #762 (line in Coconut source)
    @_coconut_match_params('0 api, kind, nat, handlers', {"api": 'Api[T.Any, T.Any]', "kind": 'str', "nat": '_coconut.typing.Callable[[T.Any], T.Any]', "handlers": 'T.Any', "return": 'T.Any'})  #766 (line in Coconut source)
    def hoistRoutes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #762 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #762 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #762 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #762 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #762 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #762 (line in Coconut source)
        if not _coconut_match_check_5:  #773 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #773 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #773 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #773 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #773 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #773 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #773 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Several):  #773 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_42, Several, 'Several', 1)  #773 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_43  #773 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_44  #773 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_45  #773 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #773 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_46[0]  #773 (line in Coconut source)
                        if not _coconut_match_kwargs:  #773 (line in Coconut source)
                            _coconut_match_check_5 = True  #773 (line in Coconut source)
            if _coconut_match_check_5:  #773 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #773 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #773 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #773 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #773 (line in Coconut source)

                return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #774 (line in Coconut source)

        if not _coconut_match_check_5:  #775 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #775 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #775 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #775 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #775 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #775 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #775 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, NamedRoutes):  #775 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_47  #775 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_48  #775 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_49  #775 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_50  #775 (line in Coconut source)
                    if not _coconut_match_kwargs:  #775 (line in Coconut source)
                        _coconut_match_check_5 = True  #775 (line in Coconut source)
            if _coconut_match_check_5:  #775 (line in Coconut source)
                api = _coconut_match_set_name_api  #775 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #775 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #775 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #775 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #775 (line in Coconut source)
                    name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #776 (line in Coconut source)
                    for name, inner in api.named().items()})  #777 (line in Coconut source)

        if not _coconut_match_check_5:  #779 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #779 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #779 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #779 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #779 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #779 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Under):  #779 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_51, Under, 'Under', 2)  #779 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_52  #779 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_53  #779 (line in Coconut source)
                    if (_coconut_match_temp_54 is not None) and (  #779 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_54[1], Endpoint)):  #780 (line in Coconut source)
                        if not _coconut_match_kwargs:  #779 (line in Coconut source)
                            _coconut_match_check_5 = True  #779 (line in Coconut source)
            if _coconut_match_check_5:  #779 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #779 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #779 (line in Coconut source)

                return lambda *args: nat(handler(*args))  #784 (line in Coconut source)

        if not _coconut_match_check_5:  #785 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #785 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #785 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #785 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #785 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #785 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #785 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Under):  #785 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_55, Under, 'Under', 2)  #785 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_56  #785 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_57  #785 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_58  #785 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #785 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_59[0]  #785 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_59[1]  #785 (line in Coconut source)
                        if not _coconut_match_kwargs:  #785 (line in Coconut source)
                            _coconut_match_check_5 = True  #785 (line in Coconut source)
            if _coconut_match_check_5:  #785 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #785 (line in Coconut source)
                api = _coconut_match_set_name_api  #785 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #785 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #785 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #785 (line in Coconut source)

                go = _coconut_partial(hoistRoutes, api, kind, nat)  #786 (line in Coconut source)
                if countArgs(parts, kind):  #787 (line in Coconut source)
                    return (lambda *args: go(handlers(*args)))  #787 (line in Coconut source)
                return _coconut_tail_call_of(go)(handlers)  #787 (line in Coconut source)

        if not _coconut_match_check_5:  #788 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #788 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #788 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #788 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #788 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #788 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_60  #788 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_61  #788 (line in Coconut source)
                    if not _coconut_match_kwargs:  #788 (line in Coconut source)
                        _coconut_match_check_5 = True  #788 (line in Coconut source)
            if _coconut_match_check_5:  #788 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #788 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #788 (line in Coconut source)

                return lambda: nat(handler())  #788 (line in Coconut source)

        if not _coconut_match_check_5:  #789 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #789 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #789 (line in Coconut source)
                if _coconut_match_args[1] == "clientArgs":  #789 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #789 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #789 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #789 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Raw):  #789 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_62, Raw, 'Raw', 0)  #789 (line in Coconut source)
                        _coconut_match_set_name_nat = _coconut_match_temp_63  #789 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_64  #789 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #789 (line in Coconut source)
                            if not _coconut_match_kwargs:  #789 (line in Coconut source)
                                _coconut_match_check_5 = True  #789 (line in Coconut source)
            if _coconut_match_check_5:  #789 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #789 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #789 (line in Coconut source)

                return lambda method: nat(handler(method))  #789 (line in Coconut source)

        if not _coconut_match_check_5:  #790 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #790 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #790 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #790 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_66  #790 (line in Coconut source)
                if not _coconut_match_kwargs:  #790 (line in Coconut source)
                    _coconut_match_check_5 = True  #790 (line in Coconut source)
            if _coconut_match_check_5:  #790 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #790 (line in Coconut source)

                return handler  #790 (line in Coconut source)



        if _coconut_match_check_5 is False:  #762 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hoistRoutes:', _coconut_match_args, _coconut_match_kwargs)  #762 (line in Coconut source)




def _checked(  #793 (line in Coconut source)
    parts: T.Tuple[T.Any, ...],  #794 (line in Coconut source)
    kind: str,  #795 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #796 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #797 (line in Coconut source)
    wants = [part for part in parts if countArgs((part,), kind)]  #798 (line in Coconut source)
    if len(args) != len(wants):  #799 (line in Coconut source)
        raise TypeError(  #800 (line in Coconut source)
            f"this route takes {len(wants)} arguments ({', '.join(map(repr, wants))}), but {len(args)} were given")  #801 (line in Coconut source)
    return args  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #793 (line in Coconut source)


if TYPE_CHECKING:  #806 (line in Coconut source)
    @_coconut_tco  #806 (line in Coconut source)
    def _after(parts: T.Any, args: T.Any, state: T.Any, kind: str, supply: T.Any) -> T.Any:  #806 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #806 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #809 (line in Coconut source)
            return state  #809 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) >= 1:  #810 (line in Coconut source)
            part = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #810 (line in Coconut source)
            rest = _coconut.tuple(parts)[1:]  #810 (line in Coconut source)
            n = countArgs((part,), kind)  #811 (line in Coconut source)
            return _after(rest, args[n:], supply(part, args[:n], state), kind, supply)  #812 (line in Coconut source)


        raise _coconut.NotImplementedError  #806 (line in Coconut source)
else:  #806 (line in Coconut source)
    @_coconut_tco  #806 (line in Coconut source)
    @_coconut_match_params('1 parts, args, state, kind, supply', {"parts": 'T.Any', "args": 'T.Any', "state": 'T.Any', "kind": 'str', "supply": 'T.Any', "return": 'T.Any'})  #807 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #806 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #806 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #806 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #806 (line in Coconut source)
        while True:  #806 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #806 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #806 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #806 (line in Coconut source)
            if not _coconut_match_check_6:  #809 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("state" not in _coconut_match_kwargs):  #809 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #809 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[2]  #809 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 0):  #809 (line in Coconut source)
                        if not _coconut_match_kwargs:  #809 (line in Coconut source)
                            _coconut_match_check_6 = True  #809 (line in Coconut source)
                if _coconut_match_check_6:  #809 (line in Coconut source)
                    state = _coconut_match_set_name_state  #809 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #809 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #809 (line in Coconut source)

                    return state  #809 (line in Coconut source)

            if not _coconut_match_check_6:  #810 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)):  #810 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #810 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #810 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #810 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("kind")  #810 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #810 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) >= 1):  #810 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_68[0]  #810 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_69  #810 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_70  #810 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_71  #810 (line in Coconut source)
                        _coconut_match_set_name_supply = _coconut_match_temp_72  #810 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut.tuple(_coconut_match_temp_68)[1:]  #810 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_73  #810 (line in Coconut source)
                        if not _coconut_match_kwargs:  #810 (line in Coconut source)
                            _coconut_match_check_6 = True  #810 (line in Coconut source)
                if _coconut_match_check_6:  #810 (line in Coconut source)
                    part = _coconut_match_set_name_part  #810 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #810 (line in Coconut source)
                    args = _coconut_match_set_name_args  #810 (line in Coconut source)
                    state = _coconut_match_set_name_state  #810 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #810 (line in Coconut source)
                    supply = _coconut_match_set_name_supply  #810 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #810 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #810 (line in Coconut source)

                    n = countArgs((part,), kind)  #811 (line in Coconut source)
                    try:  #812 (line in Coconut source)
                        _coconut_tre_check_0 = _after is _coconut_recursive_func_0  #812 (line in Coconut source)
                    except _coconut.NameError:  #812 (line in Coconut source)
                        _coconut_tre_check_0 = False  #812 (line in Coconut source)
                    if _coconut_tre_check_0:  #812 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(rest, args[n:], supply(part, args[:n], state), kind, supply)  #812 (line in Coconut source)
                        continue  #812 (line in Coconut source)
                    else:  #812 (line in Coconut source)
                        return _coconut_tail_call_of(_after)(rest, args[n:], supply(part, args[:n], state), kind, supply)  #812 (line in Coconut source)




            if _coconut_match_check_6 is False:  #806 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after:', _coconut_match_args, _coconut_match_kwargs)  #806 (line in Coconut source)
            return None  #806 (line in Coconut source)

    _coconut_recursive_func_0 = _after  #806 (line in Coconut source)



__all__ = [  #815 (line in Coconut source)
    "Api",  #816 (line in Coconut source)
    "Endpoint",  #817 (line in Coconut source)
    "Several",  #818 (line in Coconut source)
    "Under",  #819 (line in Coconut source)
    "Combinator",  #820 (line in Coconut source)
    "Steps",  #821 (line in Coconut source)
    "CaptureOf",  #822 (line in Coconut source)
    "Capture",  #823 (line in Coconut source)
    "Capture_",  #824 (line in Coconut source)
    "CaptureAll",  #825 (line in Coconut source)
    "QueryParamOf",  #826 (line in Coconut source)
    "QueryParam",  #827 (line in Coconut source)
    "QueryParam_",  #828 (line in Coconut source)
    "QueryParams",  #829 (line in Coconut source)
    "QueryFlag",  #830 (line in Coconut source)
    "QueryString",  #831 (line in Coconut source)
    "HeaderOf",  #832 (line in Coconut source)
    "Header",  #833 (line in Coconut source)
    "Header_",  #834 (line in Coconut source)
    "Host",  #835 (line in Coconut source)
    "ReqBodyOf",  #836 (line in Coconut source)
    "ReqBody",  #837 (line in Coconut source)
    "ReqBody_",  #838 (line in Coconut source)
    "RemoteHost",  #839 (line in Coconut source)
    "IsSecure",  #840 (line in Coconut source)
    "HttpVersion",  #841 (line in Coconut source)
    "Vault",  #842 (line in Coconut source)
    "WithResource",  #843 (line in Coconut source)
    "Summary",  #844 (line in Coconut source)
    "Description",  #845 (line in Coconut source)
    "Fragment",  #846 (line in Coconut source)
    "WithNamedContext",  #847 (line in Coconut source)
    "BasicAuthData",  #848 (line in Coconut source)
    "BasicAuth",  #849 (line in Coconut source)
    "AuthenticatedRequest",  #850 (line in Coconut source)
    "AuthProtect",  #851 (line in Coconut source)
    "Verb",  #852 (line in Coconut source)
    "VerbOf",  #853 (line in Coconut source)
    "Get",  #854 (line in Coconut source)
    "Post",  #855 (line in Coconut source)
    "Put",  #856 (line in Coconut source)
    "Delete",  #857 (line in Coconut source)
    "Patch",  #858 (line in Coconut source)
    "PostCreated",  #859 (line in Coconut source)
    "PutCreated",  #860 (line in Coconut source)
    "GetAccepted",  #861 (line in Coconut source)
    "PostAccepted",  #862 (line in Coconut source)
    "DeleteAccepted",  #863 (line in Coconut source)
    "PatchAccepted",  #864 (line in Coconut source)
    "PutAccepted",  #865 (line in Coconut source)
    "GetNonAuthoritative",  #866 (line in Coconut source)
    "PostNonAuthoritative",  #867 (line in Coconut source)
    "DeleteNonAuthoritative",  #868 (line in Coconut source)
    "PatchNonAuthoritative",  #869 (line in Coconut source)
    "PutNonAuthoritative",  #870 (line in Coconut source)
    "GetResetContent",  #871 (line in Coconut source)
    "PostResetContent",  #872 (line in Coconut source)
    "GetPartialContent",  #873 (line in Coconut source)
    "NoContentVerb",  #874 (line in Coconut source)
    "GetNoContent",  #875 (line in Coconut source)
    "PostNoContent",  #876 (line in Coconut source)
    "DeleteNoContent",  #877 (line in Coconut source)
    "PatchNoContent",  #878 (line in Coconut source)
    "PutNoContent",  #879 (line in Coconut source)
    "WithStatus",  #880 (line in Coconut source)
    "UVerb",  #881 (line in Coconut source)
    "Raw",  #882 (line in Coconut source)
    "EmptyAPI",  #883 (line in Coconut source)
    "NamedRoutes",  #884 (line in Coconut source)
    "StreamOf",  #885 (line in Coconut source)
    "Stream",  #886 (line in Coconut source)
    "StreamGet",  #887 (line in Coconut source)
    "StreamPost",  #888 (line in Coconut source)
    "StreamBody",  #889 (line in Coconut source)
    "Route",  #890 (line in Coconut source)
    "countArgs",  #891 (line in Coconut source)
    "routesOf",  #892 (line in Coconut source)
    "eachRoute",  #893 (line in Coconut source)
    "hoistRoutes"]  #894 (line in Coconut source)
