#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa73b7b04

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../prelude-source/ListT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
ListT (the list-t package): a list whose elements each take an action to get.

ListT(m) wraps an action that results in Nothing at the end of the list, or
Just an element and the rest of it. In a do block, awaiting a ListT goes on
once for each of its elements, whose results are all concatenated:

    @do
    async def pairs(n: int) -> ListT[IO, (int; int)]:
        x = await fromFoldable(range(n))
        y = await fromFoldable(range(x))
        await lift(print((x, y)))
        return pure((x, y))

    pairs(1000) |> take$(3) |> toList  # an IO, which only prints 3 of them

This module is meant to be imported qualified. StmContainers' containers are
listed as ListTs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #21 (line in Coconut source)

from prelude.base.classes import Monadic  #23 (line in Coconut source)
from prelude.base.classes import Pure  #23 (line in Coconut source)
from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import alt  #23 (line in Coconut source)
from prelude.base.classes import asActionOf  #23 (line in Coconut source)
from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import empty  #23 (line in Coconut source)
from prelude.base.classes import liftIO  #23 (line in Coconut source)
from prelude.base.classes import onwards  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.foldable import toList as _toList  #24 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import maybe  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #26 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #26 (line in Coconut source)
from prelude.Control.Foldl import FoldM  #27 (line in Coconut source)


_unfold = unfold  #30 (line in Coconut source)


# (a list that's worked out when it's needed, so that it can be infinite)
class _Later(_coconut.typing.NamedTuple("_Later", [("thunk", '_coconut.typing.Callable[[], T.Any]')])):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('thunk',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #34 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #57 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('action',)  #37 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'ListT[_coconut.typing.Any, _coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def action(self) -> 'T.Any':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.NamedTuple("ListT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class ListT(_coconut_data_fields_ListT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #37 (line in Coconut source)
    """
    newtype ListT m a = ListT (m (Maybe (a, ListT m a)))
    """  #40 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('action',)  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        action: T.Any  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    @staticmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ListT[T.Any, _coconut_typevar_B_0]:  #43 (line in Coconut source)
        return _coconut_tail_call_of(cons)(x, _end)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ListT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(_along)(lambda x, rest: pure(Just((func(x), rest))), _coconut_partial(fmap, func), self)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ListT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ListT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(_delay)(lambda: _bind(self, func, uncons(self)))  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __fail__(msg: str) -> ListT[T.Any, T.Any]:  #52 (line in Coconut source)
        return _end  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __empty__() -> ListT[T.Any, T.Any]:  #55 (line in Coconut source)
        return _end  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __alt__(self, other: ListT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> ListT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(_delay)(  #57 (line in Coconut source)
            lambda: ((onwards)(uncons(self), (lambda found: _append(found, other)))))  #58 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __mempty__() -> ListT[T.Any, T.Any]:  #62 (line in Coconut source)
        return _end  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __mappend__(self, other: ListT[_coconut_typevar_M_0, T.Any]) -> ListT[_coconut_typevar_M_0, T.Any]:  #64 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __lift__(m: T.Any) -> ListT[T.Any, T.Any]:  #67 (line in Coconut source)
        return ListT((fmap)(lambda x: Just((x, _end)), m))  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ListT[T.Any, T.Any]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__lift__)(liftIO(io))  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ListT[T.Any, _coconut_typevar_A_0]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(_delay)(  #72 (line in Coconut source)
            lambda: ((fmap)(_coconut_lambda_partial(fmap, lambda found: (found[0], found[1].__hoist__(nat))), nat(uncons(self)))))  #73 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __embed__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> ListT[T.Any, _coconut_typevar_A_0]:  #76 (line in Coconut source)
        return _coconut_tail_call_of((bind))(func(uncons(self)), _coconut_lambda_partial(maybe, _end, lambda found: cons(found[0], found[1].__embed__(func))))  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __msplit__(self) -> ListT[_coconut_typevar_M_0, T.Any]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__lift__)(uncons(self))  #79 (line in Coconut source)


    def __repr__(self) -> str:  #81 (line in Coconut source)
        return "<ListT>"  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #81 (line in Coconut source)

_end: ListT[T.Any, T.Any] = ListT(pure(nothing))  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


def _delay(thunk: _coconut.typing.Callable[[], T.Any]) -> ListT[T.Any, T.Any]:  #87 (line in Coconut source)
    return ListT(_Later(thunk))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delay)  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _as_list(m: T.Any) -> ListT[T.Any, T.Any]:  #90 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _end)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_list)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _along(on_element: _coconut.typing.Callable[[T.Any, T.Any], T.Any], rec: _coconut.typing.Callable[[T.Any], T.Any], xs: ListT[T.Any, T.Any]) -> ListT[T.Any, T.Any]:  #93 (line in Coconut source)
    """The list whose steps are on_element of an element and rec of the ones after it."""  #94 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: (onwards)(uncons(xs), _coconut_lambda_partial(maybe, pure(nothing), lambda found: on_element(found[0], rec(found[1])))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #93 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _append(found: Maybe[T.Any], other: T.Any) -> T.Any:  #98 (line in Coconut source)
    if (isinstance)(found, Just):  #99 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just((found.x[0], _delay(lambda: uncons(found.x[1].__alt__(other))))))  #99 (line in Coconut source)
    return _coconut_tail_call_of(uncons)(  #99 (line in Coconut source)
        other)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #98 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _bind(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], step: T.Any) -> T.Any:  #104 (line in Coconut source)
    _coconut_case_match_to_0 = step  #105 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #106 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #106 (line in Coconut source)
        x = _coconut_sentinel  #106 (line in Coconut source)
        rest = _coconut_sentinel  #106 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #106 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #106 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #106 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Just):  #106 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #106 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[0]  #106 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #106 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #106 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #106 (line in Coconut source)
    if _coconut_case_match_check_0:  #106 (line in Coconut source)
        x = _coconut_match_set_name_x  #106 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #106 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #106 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((x, rest))):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_bound)(rest, func, uncons(func(x)))  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #108 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
            return _coconut_tail_call_of(pure)(nothing)  #109 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            try: assert not _coconut.isinstance(step, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #110 (line in Coconut source)
            finally: pass  #110 (line in Coconut source)
        return _coconut_tail_call_of((bind))(step, _coconut_lambda_partial(maybe, pure(nothing), lambda found: _bound(found[1], func, uncons(func(found[0])))))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #104 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _bound(rest: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], step: T.Any) -> T.Any:  #114 (line in Coconut source)
    """The elements that func gave, step being the first of them, and then those of the rest."""  #115 (line in Coconut source)
    _coconut_case_match_to_1 = step  #116 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #117 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #117 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_sentinel  #117 (line in Coconut source)
        _coconut_match_set_name_more = _coconut_sentinel  #117 (line in Coconut source)
        y = _coconut_sentinel  #117 (line in Coconut source)
        more = _coconut_sentinel  #117 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Pure):  #117 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #117 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #117 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_6, Just):  #117 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #117 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7[0]  #117 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #117 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8[0]  #117 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_8[1]  #117 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #117 (line in Coconut source)
    if _coconut_case_match_check_1:  #117 (line in Coconut source)
        y = _coconut_match_set_name_y  #117 (line in Coconut source)
        more = _coconut_match_set_name_more  #117 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #117 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((y, more))):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #117 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just((y, _delay(lambda: _bound(rest, func, uncons(more))))))  #118 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #119 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Pure):  #119 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #119 (line in Coconut source)
                _coconut_case_match_check_1 = True  #119 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #119 (line in Coconut source)
            return _coconut_tail_call_of(_bind)(rest, func, uncons(rest))  #120 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            try: assert not _coconut.isinstance(step, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #121 (line in Coconut source)
            finally: pass  #121 (line in Coconut source)
        return _coconut_tail_call_of((bind))(step, (lambda found: _bound(rest, func, pure(found))))  #122 (line in Coconut source)


# Running a list:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #114 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def uncons(xs: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    uncons :: ListT m a -> m (Maybe (a, ListT m a))
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(((lambda m: m.thunk() if (isinstance)(m, _Later) else m)))(_as_list(xs).action)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def head(xs: T.Any) -> T.Any:  #135 (line in Coconut source)
    """
    head :: Monad m => ListT m a -> m (Maybe a)
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((0))), uncons(xs))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def tail(xs: T.Any) -> T.Any:  #142 (line in Coconut source)
    """
    tail :: Monad m => ListT m a -> m (Maybe (ListT m a))
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((1))), uncons(xs))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def null(xs: T.Any) -> T.Any:  #149 (line in Coconut source)
    """
    null :: Monad m => ListT m a -> m Bool
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: not (isinstance)(found, Just), uncons(xs))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def alternate(xs: T.Any) -> T.Any:  #156 (line in Coconut source)
    """
    alternate :: (Alternative m, Monad m) => ListT m a -> m a
    -- each element, with <|> between them
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(alternateHoisting)(ident, xs)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternate)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def alternateHoisting(nat: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    alternateHoisting :: (Monad n, Alternative n) => (forall a. m a -> n a) -> ListT m a -> n a
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((bind))(nat(uncons(xs)), _coconut_lambda_partial(maybe, empty, lambda found: (alt)(pure(found[0]), alternateHoisting(nat, found[1]))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternateHoisting)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def fold(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, xs: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    fold :: Monad m => (b -> a -> m b) -> b -> ListT m a -> m b
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(foldMaybe)(lambda acc_, x: _justs(step(acc_, x)), acc, xs)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #171 (line in Coconut source)


if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def _justs(m: T.Any) -> T.Any:  #178 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #180 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Pure)(m)[0]  #180 (line in Coconut source)
            return Pure(Just(_coconut_case_x_0))  #180 (line in Coconut source)
        return (fmap)(lambda x: Just(x), m)  #181 (line in Coconut source)


else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #179 (line in Coconut source)
    def _justs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        if not _coconut_match_check_0:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Pure):  #180 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #180 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)

                return _coconut_tail_call_of(Pure)(Just(x))  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #181 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_12  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                m = _coconut_match_set_name_m  #181 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda x: Just(x), m)  #181 (line in Coconut source)



        if _coconut_match_check_0 is False:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _justs:', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)




@_coconut_tco  #184 (line in Coconut source)
def foldMaybe(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, xs: T.Any) -> T.Any:  #184 (line in Coconut source)
    """
    foldMaybe :: Monad m => (b -> a -> m (Maybe b)) -> b -> ListT m a -> m b
    -- until step results in Nothing
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(_fold_step)(step, acc, uncons(xs))  #189 (line in Coconut source)


# (a loop, as long as there are no actions to run)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMaybe)  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _fold_step(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, found: T.Any) -> T.Any:  #193 (line in Coconut source)
    _coconut_case_match_to_2 = found  #194 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #195 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #195 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #195 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #195 (line in Coconut source)
        x = _coconut_sentinel  #195 (line in Coconut source)
        rest = _coconut_sentinel  #195 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Pure):  #195 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #195 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_temp_13[0]  #195 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_14, Just):  #195 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #195 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #195 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #195 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #195 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #195 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #195 (line in Coconut source)
    if _coconut_case_match_check_2:  #195 (line in Coconut source)
        x = _coconut_match_set_name_x  #195 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #195 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #195 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((x, rest))):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #195 (line in Coconut source)
        return _coconut_tail_call_of(_fold_rest)(step, acc, step(acc, x), rest)  #196 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #197 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Pure):  #197 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_2, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #197 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #197 (line in Coconut source)
                _coconut_case_match_check_2 = True  #197 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #197 (line in Coconut source)
            return _coconut_tail_call_of(pure)(acc)  #198 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            try: assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #199 (line in Coconut source)
            finally: pass  #199 (line in Coconut source)
        return _coconut_tail_call_of((bind))(found, (lambda x: _fold_step(step, acc, Pure(x))))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_step)  #193 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _fold_rest(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, done: T.Any, rest: T.Any) -> T.Any:  #203 (line in Coconut source)
    _coconut_case_match_to_3 = done  #204 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #205 (line in Coconut source)
    if TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #205 (line in Coconut source)
        _coconut_match_set_name_new_acc = _coconut_sentinel  #205 (line in Coconut source)
        new_acc = _coconut_sentinel  #205 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Pure):  #205 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #205 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_temp_18[0]  #205 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_19, Just):  #205 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #205 (line in Coconut source)
                    _coconut_match_set_name_new_acc = _coconut_match_temp_20[0]  #205 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #205 (line in Coconut source)
    if _coconut_case_match_check_3:  #205 (line in Coconut source)
        new_acc = _coconut_match_set_name_new_acc  #205 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #205 (line in Coconut source)
        return _coconut_tail_call_of(_fold_step)(step, new_acc, uncons(rest))  #206 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #207 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Pure):  #207 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_3, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #207 (line in Coconut source)
                _coconut_case_match_check_3 = True  #207 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #207 (line in Coconut source)
            return _coconut_tail_call_of(pure)(acc)  #208 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            try: assert not _coconut.isinstance(done, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #209 (line in Coconut source)
            finally: pass  #209 (line in Coconut source)
        return _coconut_tail_call_of((bind))(done, (lambda x: _fold_rest(step, acc, Pure(x), rest)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_rest)  #203 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def applyFoldM(f: FoldM[T.Any, T.Any], xs: T.Any) -> T.Any:  #213 (line in Coconut source)
    """
    applyFoldM :: Monad m => FoldM m i o -> ListT m i -> m o
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(f.begin, (lambda acc: fold(f.step, acc, xs))), f.done)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFoldM)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def toList(xs: T.Any) -> T.Any:  #220 (line in Coconut source)
    """
    toList :: Monad m => ListT m a -> m [a]
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda linked: _from_linked(linked)[::-1], _linked(xs))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def toReverseList(xs: T.Any) -> T.Any:  #227 (line in Coconut source)
    """
    toReverseList :: Monad m => ListT m a -> m [a]
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_linked, _linked(xs))  #231 (line in Coconut source)


# (adding to a tuple would copy it)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toReverseList)  #227 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _linked(xs: T.Any) -> T.Any:  #235 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda acc, x: pure((x, acc)), (), xs)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #235 (line in Coconut source)


def _from_linked(linked: T.Any) -> T.List[T.Any]:  #238 (line in Coconut source)
    return (list)(_unfold(lambda rest: (rest[0], rest[1]) if rest else None, linked))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_linked)  #238 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def traverse_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #242 (line in Coconut source)
    """
    traverse_ :: Monad m => (a -> m ()) -> ListT m a -> m ()
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda _, x: func(x), (), xs)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def splitAt(n: int, xs: T.Any) -> T.Any:  #249 (line in Coconut source)
    """
    splitAt :: Monad m => Int -> ListT m a -> m ([a], ListT m a)
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_split_at)(n, (), xs)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _split_at(n: int, taken: T.Any, xs: T.Any) -> T.Any:  #256 (line in Coconut source)
    while True:  #256 (line in Coconut source)
        if n <= 0:  #257 (line in Coconut source)
            return _coconut_tail_call_of(pure)((_from_linked(taken)[::-1], xs))  #258 (line in Coconut source)
        found = uncons(xs)  #259 (line in Coconut source)
        _coconut_case_match_to_4 = found  #260 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #261 (line in Coconut source)
        if TYPE_CHECKING:  #261 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #261 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #261 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #261 (line in Coconut source)
            x = _coconut_sentinel  #261 (line in Coconut source)
            rest = _coconut_sentinel  #261 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Pure):  #261 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_4, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #261 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_temp_22[0]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #261 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #261 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24[0]  #261 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #261 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_25[0]  #261 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_25[1]  #261 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #261 (line in Coconut source)
        if _coconut_case_match_check_4:  #261 (line in Coconut source)
            x = _coconut_match_set_name_x  #261 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #261 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #261 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((x, rest))):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #261 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #261 (line in Coconut source)
            try:  #262 (line in Coconut source)
                _coconut_tre_check_0 = _split_at is _coconut_recursive_func_0  #262 (line in Coconut source)
            except _coconut.NameError:  #262 (line in Coconut source)
                _coconut_tre_check_0 = False  #262 (line in Coconut source)
            if _coconut_tre_check_0:  #262 (line in Coconut source)
                (n, taken, xs,) = (n - 1, (x, taken), rest,)  #262 (line in Coconut source)
                continue  #262 (line in Coconut source)
            else:  #262 (line in Coconut source)
                return _coconut_tail_call_of(_split_at)(n - 1, (x, taken), rest)  #262 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #263 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Pure):  #263 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                if _coconut_match_temp_26 is not None:  #263 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #263 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #263 (line in Coconut source)
                try:  #264 (line in Coconut source)
                    _coconut_tre_check_0 = _split_at is _coconut_recursive_func_0  #264 (line in Coconut source)
                except _coconut.NameError:  #264 (line in Coconut source)
                    _coconut_tre_check_0 = False  #264 (line in Coconut source)
                if _coconut_tre_check_0:  #264 (line in Coconut source)
                    (n, taken, xs,) = (0, taken, _end,)  #264 (line in Coconut source)
                    continue  #264 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    return _coconut_tail_call_of(_split_at)(0, taken, _end)  #264 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                try: assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #265 (line in Coconut source)
                finally: pass  #265 (line in Coconut source)
            return _coconut_tail_call_of((bind))(found, _coconut_lambda_partial(maybe, _split_at(0, taken, _end), lambda x: _split_at(n - 1, (x[0], taken), x[1])))  #266 (line in Coconut source)
        return None  #256 (line in Coconut source)




_coconut_recursive_func_0 = _split_at  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_at)  #256 (line in Coconut source)


def cons(x: T.Any, xs: T.Any) -> ListT[T.Any, T.Any]:  #272 (line in Coconut source)
    """
    cons :: Monad m => a -> ListT m a -> ListT m a
    """  #275 (line in Coconut source)
    return ListT(pure(Just((x, xs))))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def fromFoldable(xs: T.Any) -> ListT[T.Any, T.Any]:  #279 (line in Coconut source)
    """
    fromFoldable :: (Monad m, Foldable f) => f a -> ListT m a
    -- (elements are only taken from xs as they're needed)
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(_from)(reiterable(_toList(xs)))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFoldable)  #279 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _from(xs: T.Any) -> ListT[T.Any, T.Any]:  #287 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: _from_iterator(iter(xs)))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from)  #287 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _from_iterator(it: T.Iterator[T.Any]) -> T.Any:  #290 (line in Coconut source)
    _coconut_case_match_to_5 = tuple(_coconut_iter_getitem(it, _coconut.slice(None, 1)))  #291 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #292 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #292 (line in Coconut source)
        x = _coconut_sentinel  #292 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 1):  #292 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_5[0]  #292 (line in Coconut source)
        _coconut_case_match_check_5 = True  #292 (line in Coconut source)
    if _coconut_case_match_check_5:  #292 (line in Coconut source)
        x = _coconut_match_set_name_x  #292 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #292 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x,):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #292 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just((x, ListT(_Later(memoize()(lambda: _from_iterator(it)))))))  #293 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #294 (line in Coconut source)
        return _coconut_tail_call_of(pure)(nothing)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_iterator)  #290 (line in Coconut source)


def fromMVar(var: MVar[T.Any]) -> ListT[T.Any, T.Any]:  #298 (line in Coconut source)
    """
    fromMVar :: MonadIO m => MVar (Maybe a) -> ListT m a
    -- what's put in var, until that's Nothing
    """  #302 (line in Coconut source)
    return ListT((fmap)(_coconut_lambda_partial(fmap, lambda x: (x, fromMVar(var))), liftIO(takeMVar(var))))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMVar)  #298 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], seed: T.Any) -> ListT[T.Any, T.Any]:  #306 (line in Coconut source)
    """
    unfold :: Monad m => (b -> Maybe (a, b)) -> b -> ListT m a
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(unfoldM)(_coconut_base_compose(func, (pure, 0, False)), seed)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def unfoldM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> ListT[T.Any, T.Any]:  #313 (line in Coconut source)
    """
    unfoldM :: Monad m => (b -> m (Maybe (a, b))) -> b -> ListT m a
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: (fmap)(_coconut_lambda_partial(fmap, lambda found: (found[0], unfoldM(func, found[1]))), func(seed)))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def repeat(x: T.Any) -> ListT[T.Any, T.Any]:  #320 (line in Coconut source)
    """
    repeat :: Monad m => a -> ListT m a
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: pure(Just((x, repeat(x)))))  #324 (line in Coconut source)


# Changing lists, which only does anything once they're run:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #320 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def traverse(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> ListT[T.Any, T.Any]:  #330 (line in Coconut source)
    """
    traverse :: Monad m => (a -> m b) -> ListT m a -> ListT m b
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(_along)(lambda x, rest: (fmap)(lambda y: Just((y, rest)), func(x)), _coconut_partial(traverse, func), xs)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def take(n: int, xs: T.Any) -> ListT[T.Any, T.Any]:  #337 (line in Coconut source)
    """
    take :: Monad m => Int -> ListT m a -> ListT m a
    """  #340 (line in Coconut source)
    if n <= 0:  #341 (line in Coconut source)
        return _end  #341 (line in Coconut source)
    return _coconut_tail_call_of(_along)(lambda x, rest: pure(Just((x, rest))), _coconut_partial(take, n - 1), xs)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def drop(n: int, xs: T.Any) -> ListT[T.Any, T.Any]:  #344 (line in Coconut source)
    """
    drop :: Monad m => Int -> ListT m a -> ListT m a
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: _dropped(n, xs))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _dropped(n: int, xs: T.Any) -> T.Any:  #351 (line in Coconut source)
    while True:  #351 (line in Coconut source)
        if n <= 0:  #352 (line in Coconut source)
            return _coconut_tail_call_of(uncons)(xs)  #353 (line in Coconut source)
        found = uncons(xs)  #354 (line in Coconut source)
        _coconut_case_match_to_6 = found  #355 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #356 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #356 (line in Coconut source)
            rest = _coconut_sentinel  #356 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Pure):  #356 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_6, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #356 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Just):  #356 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Just, 'Just', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #356 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29[0]  #356 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 2):  #356 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_30[1]  #356 (line in Coconut source)
                            _coconut_case_match_check_6 = True  #356 (line in Coconut source)
        if _coconut_case_match_check_6:  #356 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #356 (line in Coconut source)
        if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #356 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((_, rest))):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #356 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #356 (line in Coconut source)
            try:  #357 (line in Coconut source)
                _coconut_tre_check_0 = _dropped is _coconut_recursive_func_1  #357 (line in Coconut source)
            except _coconut.NameError:  #357 (line in Coconut source)
                _coconut_tre_check_0 = False  #357 (line in Coconut source)
            if _coconut_tre_check_0:  #357 (line in Coconut source)
                (n, xs,) = (n - 1, rest,)  #357 (line in Coconut source)
                continue  #357 (line in Coconut source)
            else:  #357 (line in Coconut source)
                return _coconut_tail_call_of(_dropped)(n - 1, rest)  #357 (line in Coconut source)

        if _coconut_case_match_check_6 is False:  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #358 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Pure):  #358 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_6, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #358 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #358 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #358 (line in Coconut source)
                return _coconut_tail_call_of(pure)(nothing)  #359 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                try: assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #360 (line in Coconut source)
                finally: pass  #360 (line in Coconut source)
            return _coconut_tail_call_of((bind))(found, _coconut_lambda_partial(maybe, pure(nothing), lambda x: _dropped(n - 1, x[1])))  #361 (line in Coconut source)
        return None  #351 (line in Coconut source)

_coconut_recursive_func_1 = _dropped  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dropped)  #351 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def slice(n: int, xs: T.Any) -> ListT[T.Any, T.Any]:  #364 (line in Coconut source)
    """
    slice :: Monad m => Int -> ListT m a -> ListT m [a]
    -- in lists of n elements, the last of which can be shorter
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: (fmap)(lambda found: Just((found[0], slice(n, found[1]))) if found[0] else nothing, splitAt(n, xs)))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #364 (line in Coconut source)


__all__ = [  #372 (line in Coconut source)
    "ListT",  #373 (line in Coconut source)
    "uncons",  #374 (line in Coconut source)
    "head",  #375 (line in Coconut source)
    "tail",  #376 (line in Coconut source)
    "null",  #377 (line in Coconut source)
    "alternate",  #378 (line in Coconut source)
    "alternateHoisting",  #379 (line in Coconut source)
    "fold",  #380 (line in Coconut source)
    "foldMaybe",  #381 (line in Coconut source)
    "applyFoldM",  #382 (line in Coconut source)
    "toList",  #383 (line in Coconut source)
    "toReverseList",  #384 (line in Coconut source)
    "traverse_",  #385 (line in Coconut source)
    "splitAt",  #386 (line in Coconut source)
    "cons",  #387 (line in Coconut source)
    "fromFoldable",  #388 (line in Coconut source)
    "fromMVar",  #389 (line in Coconut source)
    "unfold",  #390 (line in Coconut source)
    "unfoldM",  #391 (line in Coconut source)
    "repeat",  #392 (line in Coconut source)
    "traverse",  #393 (line in Coconut source)
    "take",  #394 (line in Coconut source)
    "drop",  #395 (line in Coconut source)
    "slice"]  #396 (line in Coconut source)
