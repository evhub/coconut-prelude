#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9087895

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split("."))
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
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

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
from prelude.base.foldable import toList as _toList  #35 (line in Coconut source)
from prelude.base.types import Just  #36 (line in Coconut source)
from prelude.base.types import Maybe  #36 (line in Coconut source)
from prelude.base.types import maybe  #36 (line in Coconut source)
from prelude.base.types import nothing  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #37 (line in Coconut source)
from prelude.Control.Foldl import FoldM  #38 (line in Coconut source)


_unfold = unfold  #41 (line in Coconut source)


# (a list that's worked out when it's needed, so that it can be infinite)
class _Later(_coconut.NamedTuple("_Later", [("thunk", '_coconut.typing.Callable[[], T.Any]')])):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('thunk',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #45 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #68 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
        __match_args__ = ('action',)  #48 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'ListT[_coconut.typing.Any, _coconut.typing.Any]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def action(self) -> 'T.Any':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.NamedTuple("ListT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class ListT(_coconut_data_fields_ListT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
    """
    newtype ListT m a = ListT (m (Maybe (a, ListT m a)))
    """  #51 (line in Coconut source)

    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('action',)  #48 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        action: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #48 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #48 (line in Coconut source)
        __iter_getitem__ = None  #48 (line in Coconut source)

    @staticmethod  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ListT[T.Any, _coconut_typevar_B_0]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(cons)(x, _end)  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ListT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(_along)(lambda x, rest: pure(Just((func(x), rest))), _coconut_partial(fmap, func), self)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ListT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ListT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_delay)(lambda: _bind(self, func, uncons(self)))  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __fail__(msg: str) -> ListT[T.Any, T.Any]:  #63 (line in Coconut source)
        return _end  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __empty__() -> ListT[T.Any, T.Any]:  #66 (line in Coconut source)
        return _end  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __alt__(self, other: ListT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> ListT[_coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(_delay)(  #68 (line in Coconut source)
            lambda: ((onwards)(uncons(self), (lambda found: _append(found, other)))))  #69 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    def __mempty__() -> ListT[T.Any, T.Any]:  #73 (line in Coconut source)
        return _end  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __mappend__(  #75 (line in Coconut source)
        self,  #76 (line in Coconut source)
        other: ListT[_coconut_typevar_M_0, T.Any]  #77 (line in Coconut source)
        ) -> ListT[_coconut_typevar_M_0, T.Any]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #78 (line in Coconut source)


    @staticmethod  #80 (line in Coconut source)
    def __lift__(m: T.Any) -> ListT[T.Any, T.Any]:  #81 (line in Coconut source)
        return ListT(  #81 (line in Coconut source)
            (fmap)(lambda x: Just((x, _end)), m))  #82 (line in Coconut source)


    @staticmethod  #85 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ListT[T.Any, T.Any]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__lift__)(liftIO(io))  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ListT[T.Any, _coconut_typevar_A_0]:  #88 (line in Coconut source)
        return _coconut_tail_call_of(_delay)(  #88 (line in Coconut source)
            lambda: ((fmap)(_coconut_lambda_partial(fmap, lambda found: (found[0], found[1].__hoist__(nat))), nat(uncons(self)))))  #89 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __embed__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> ListT[T.Any, _coconut_typevar_A_0]:  #92 (line in Coconut source)
        return _coconut_tail_call_of((bind))(func(uncons(self)), _coconut_lambda_partial(maybe,  #93 (line in Coconut source)
            _end, lambda found: cons(found[0], found[1].__embed__(func))))  #94 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __msplit__(self) -> ListT[_coconut_typevar_M_0, T.Any]:  #97 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__lift__)(uncons(self))  #97 (line in Coconut source)


    def __repr__(self) -> str:  #99 (line in Coconut source)
        return "<ListT>"  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #99 (line in Coconut source)

_end: ListT[T.Any, T.Any] = ListT(pure(nothing))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


def _delay(thunk: _coconut.typing.Callable[[], T.Any]) -> ListT[T.Any, T.Any]:  #105 (line in Coconut source)
    return ListT(_Later(thunk))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delay)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _as_list(m: T.Any) -> ListT[T.Any, T.Any]:  #108 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _end)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_list)  #108 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _along(  #111 (line in Coconut source)
    on_element: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #112 (line in Coconut source)
    rec: _coconut.typing.Callable[[T.Any], T.Any],  #113 (line in Coconut source)
    xs: ListT[T.Any, T.Any]  #114 (line in Coconut source)
    ) -> ListT[T.Any, T.Any]:  #115 (line in Coconut source)
    """The list whose steps are on_element of an element and rec of the ones after it."""  #116 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(  #117 (line in Coconut source)
        lambda: (onwards)(uncons(xs), _coconut_lambda_partial(maybe,  #118 (line in Coconut source)
            pure(nothing), lambda found: on_element(found[0], rec(found[1])))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #111 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _append(found: Maybe[T.Any], other: T.Any) -> T.Any:  #124 (line in Coconut source)
    if (isinstance)(found, Just):  #125 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just((found.x[0], _delay(lambda: uncons(found.x[1].__alt__(other))))))  #125 (line in Coconut source)
    return _coconut_tail_call_of(uncons)(  #125 (line in Coconut source)
        other)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #124 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _bind(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], step: T.Any) -> T.Any:  #130 (line in Coconut source)
    _coconut_case_match_to_0 = step  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #132 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))  #132 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #132 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #132 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #132 (line in Coconut source)
            x = _coconut.unmatched  #132 (line in Coconut source)
            rest = _coconut.unmatched  #132 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #132 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #132 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #132 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #132 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #132 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #132 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #132 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #132 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0:  #132 (line in Coconut source)
            x = _coconut_match_set_name_x  #132 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #132 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #132 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((x, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
        return _coconut_tail_call_of(_bound)(rest, func, uncons(func(x)))  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #134 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #134 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
            return _coconut_tail_call_of(pure)(nothing)  #135 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            assert not _coconut.isinstance(step, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #136 (line in Coconut source)
        return _coconut_tail_call_of((bind))(step, _coconut_lambda_partial(maybe,  #137 (line in Coconut source)
            pure(nothing), lambda found: _bound(found[1], func, uncons(func(found[0])))))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #130 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _bound(rest: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], step: T.Any) -> T.Any:  #142 (line in Coconut source)
    """The elements that func gave, step being the first of them, and then those of the rest."""  #143 (line in Coconut source)
    _coconut_case_match_to_1 = step  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_sentinel  #145 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))  #145 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #145 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #145 (line in Coconut source)
            _coconut_match_set_name_more = _coconut.unmatched  #145 (line in Coconut source)
            y = _coconut.unmatched  #145 (line in Coconut source)
            more = _coconut.unmatched  #145 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #145 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #145 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_temp_5[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #145 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #145 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #145 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #145 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_8[0]  #145 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_8[1]  #145 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_1:  #145 (line in Coconut source)
            y = _coconut_match_set_name_y  #145 (line in Coconut source)
            more = _coconut_match_set_name_more  #145 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #145 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((y, more)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #145 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just((y, _delay(lambda: _bound(rest, func, uncons(more))))))  #146 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #147 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #147 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #147 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #147 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #147 (line in Coconut source)
            return _coconut_tail_call_of(_bind)(rest, func, uncons(rest))  #148 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            assert not _coconut.isinstance(step, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #149 (line in Coconut source)
        return _coconut_tail_call_of((bind))(step, (lambda found: _bound(rest, func, pure(found))))  #150 (line in Coconut source)


# Running a list:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #142 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def uncons(xs: T.Any) -> T.Any:  #156 (line in Coconut source)
    """
    uncons :: ListT m a -> m (Maybe (a, ListT m a))
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(((lambda m: m.thunk() if (_coconut.isinstance)(m, _Later) else m)))(_as_list(xs).action)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def head(xs: T.Any) -> T.Any:  #163 (line in Coconut source)
    """
    head :: Monad m => ListT m a -> m (Maybe a)
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((0))), uncons(xs))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def tail(xs: T.Any) -> T.Any:  #170 (line in Coconut source)
    """
    tail :: Monad m => ListT m a -> m (Maybe (ListT m a))
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((1))), uncons(xs))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def null(xs: T.Any) -> T.Any:  #177 (line in Coconut source)
    """
    null :: Monad m => ListT m a -> m Bool
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: not (isinstance)(found, Just), uncons(xs))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def alternate(xs: T.Any) -> T.Any:  #184 (line in Coconut source)
    """
    alternate :: (Alternative m, Monad m) => ListT m a -> m a
    -- each element, with <|> between them
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(alternateHoisting)(ident, xs)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternate)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def alternateHoisting(nat: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #192 (line in Coconut source)
    """
    alternateHoisting :: (Monad n, Alternative n) => (forall a. m a -> n a) -> ListT m a -> n a
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of((bind))(nat(uncons(xs)), _coconut_lambda_partial(maybe,  #196 (line in Coconut source)
        empty, lambda found: (alt)(pure(found[0]), alternateHoisting(nat, found[1]))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternateHoisting)  #192 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def fold(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, xs: T.Any) -> T.Any:  #201 (line in Coconut source)
    """
    fold :: Monad m => (b -> a -> m b) -> b -> ListT m a -> m b
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(foldMaybe)(lambda acc_, x: _justs(step(acc_, x)), acc, xs)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #201 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _justs(m: T.Any) -> T.Any:  #208 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #210 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(m))[0]  #210 (line in Coconut source)
            return Pure(Just(_coconut_case_x_0))  #210 (line in Coconut source)
        return (fmap)(lambda x: Just(x), m)  #211 (line in Coconut source)


else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #208 (line in Coconut source)
    def _justs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        if not _coconut_match_check_0:  #210 (line in Coconut source)
            if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #210 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #210 (line in Coconut source)
                        _coconut_match_check_0 = None  #210 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Pure, 'Pure', 1, ())  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                x = _coconut_match_set_name_x  #210 (line in Coconut source)

                return _coconut_tail_call_of(Pure)(Just(x))  #210 (line in Coconut source)

        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #211 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_12  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                m = _coconut_match_set_name_m  #211 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda x: Just(x), m)  #211 (line in Coconut source)



        if not _coconut_match_check_0:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _justs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #208 (line in Coconut source)




@_coconut_tco  #214 (line in Coconut source)
def foldMaybe(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, xs: T.Any) -> T.Any:  #214 (line in Coconut source)
    """
    foldMaybe :: Monad m => (b -> a -> m (Maybe b)) -> b -> ListT m a -> m b
    -- until step results in Nothing
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_fold_step)(step, acc, uncons(xs))  #219 (line in Coconut source)


# (a loop, as long as there are no actions to run)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMaybe)  #214 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def _fold_step(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, found: T.Any) -> T.Any:  #223 (line in Coconut source)
    _coconut_case_match_to_2 = found  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_sentinel  #225 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        _coconut_case_fact_2 = _coconut.isinstance(_coconut_case_match_to_2, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))  #225 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_2:  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #225 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #225 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #225 (line in Coconut source)
            x = _coconut.unmatched  #225 (line in Coconut source)
            rest = _coconut.unmatched  #225 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #225 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #225 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_temp_13[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #225 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #225 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #225 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #225 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #225 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #225 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #225 (line in Coconut source)
        if _coconut_case_match_check_2:  #225 (line in Coconut source)
            x = _coconut_match_set_name_x  #225 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #225 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #225 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((x, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #225 (line in Coconut source)
        return _coconut_tail_call_of(_fold_rest)(step, acc, step(acc, x), rest)  #226 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #227 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #227 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #227 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_2, Pure, 'Pure', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #227 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #227 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #227 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #227 (line in Coconut source)
            return _coconut_tail_call_of(pure)(acc)  #228 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #229 (line in Coconut source)
        return _coconut_tail_call_of((bind))(found, (lambda x: _fold_step(step, acc, Pure(x))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_step)  #223 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _fold_rest(  #233 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #234 (line in Coconut source)
    acc: T.Any,  #235 (line in Coconut source)
    done: T.Any,  #236 (line in Coconut source)
    rest: T.Any  #237 (line in Coconut source)
    ) -> T.Any:  #238 (line in Coconut source)
    _coconut_case_match_to_3 = done  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_sentinel  #240 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        _coconut_case_fact_3 = _coconut.isinstance(_coconut_case_match_to_3, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))  #240 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_3:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #240 (line in Coconut source)
            _coconut_match_set_name_new_acc = _coconut.unmatched  #240 (line in Coconut source)
            new_acc = _coconut.unmatched  #240 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #240 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #240 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_temp_18[0]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #240 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_new_acc = _coconut_match_temp_20[0]  #240 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_3:  #240 (line in Coconut source)
            new_acc = _coconut_match_set_name_new_acc  #240 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #240 (line in Coconut source)
        return _coconut_tail_call_of(_fold_step)(step, new_acc, uncons(rest))  #241 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #242 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #242 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_3, Pure, 'Pure', 1) if TYPE_CHECKING or _coconut_match_temp_18 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #242 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #242 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #242 (line in Coconut source)
            return _coconut_tail_call_of(pure)(acc)  #243 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            assert not _coconut.isinstance(done, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #244 (line in Coconut source)
        return _coconut_tail_call_of((bind))(done, (lambda x: _fold_rest(step, acc, Pure(x), rest)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_rest)  #233 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def applyFoldM(f: FoldM[T.Any, T.Any], xs: T.Any) -> T.Any:  #248 (line in Coconut source)
    """
    applyFoldM :: Monad m => FoldM m i o -> ListT m i -> m o
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(f.begin, (lambda acc: fold(f.step, acc, xs))), f.done)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFoldM)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def toList(xs: T.Any) -> T.Any:  #255 (line in Coconut source)
    """
    toList :: Monad m => ListT m a -> m [a]
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda linked: _from_linked(linked)[::-1], _linked(xs))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def toReverseList(xs: T.Any) -> T.Any:  #262 (line in Coconut source)
    """
    toReverseList :: Monad m => ListT m a -> m [a]
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_linked, _linked(xs))  #266 (line in Coconut source)


# (adding to a tuple would copy it)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toReverseList)  #262 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _linked(xs: T.Any) -> T.Any:  #270 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda acc, x: pure((x, acc)), (), xs)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #270 (line in Coconut source)


def _from_linked(linked: T.Any) -> T.List[T.Any]:  #273 (line in Coconut source)
    return (list)(_unfold(lambda rest: (rest[0], rest[1]) if rest else None, linked))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_linked)  #273 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def traverse_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #277 (line in Coconut source)
    """
    traverse_ :: Monad m => (a -> m ()) -> ListT m a -> m ()
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(fold)(lambda _, x: func(x), (), xs)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def splitAt(n: int, xs: T.Any) -> T.Any:  #284 (line in Coconut source)
    """
    splitAt :: Monad m => Int -> ListT m a -> m ([a], ListT m a)
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(_split_at)(n, (), xs)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _split_at(n: int, taken: T.Any, xs: T.Any) -> T.Any:  #291 (line in Coconut source)
    while True:  #291 (line in Coconut source)
        if n <= 0:  #292 (line in Coconut source)
            return _coconut_tail_call_of(pure)((_from_linked(taken)[::-1], xs))  #293 (line in Coconut source)
        found = uncons(xs)  #294 (line in Coconut source)
        _coconut_case_match_to_4 = found  #295 (line in Coconut source)
        if not TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_sentinel  #296 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #296 (line in Coconut source)
        if not TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_case_fact_4 = _coconut.isinstance(_coconut_case_match_to_4, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))  #296 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_4:  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #296 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #296 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #296 (line in Coconut source)
                x = _coconut.unmatched  #296 (line in Coconut source)
                rest = _coconut.unmatched  #296 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #296 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_4, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #296 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22[0]  #296 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #296 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #296 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_24[0]  #296 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2):  #296 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_25[0]  #296 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_25[1]  #296 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #296 (line in Coconut source)
            if _coconut_case_match_check_4:  #296 (line in Coconut source)
                x = _coconut_match_set_name_x  #296 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #296 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #296 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((x, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #296 (line in Coconut source)
            try:  #297 (line in Coconut source)
                _coconut_tre_check_0 = _split_at is _coconut_recursive_func_0  #297 (line in Coconut source)
            except _coconut.NameError:  #297 (line in Coconut source)
                _coconut_tre_check_0 = False  #297 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #297 (line in Coconut source)
                (n, taken, xs,) = (n - 1, (x, taken), rest,)  #297 (line in Coconut source)
                continue  #297 (line in Coconut source)
            else:  #297 (line in Coconut source)
                return _coconut_tail_call_of(_split_at)(n - 1, (x, taken), rest)  #297 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #298 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4:  #298 (line in Coconut source)
                if TYPE_CHECKING:  #298 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #298 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #298 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Pure, 'Pure', 1) if TYPE_CHECKING or _coconut_match_temp_22 is not _coconut_case_match_to_4 else _coconut_case_match_to_4  # type: _coconut_matched_fields  #298 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #298 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #298 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #298 (line in Coconut source)
                try:  #299 (line in Coconut source)
                    _coconut_tre_check_0 = _split_at is _coconut_recursive_func_0  #299 (line in Coconut source)
                except _coconut.NameError:  #299 (line in Coconut source)
                    _coconut_tre_check_0 = False  #299 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #299 (line in Coconut source)
                    (n, taken, xs,) = (0, taken, _end,)  #299 (line in Coconut source)
                    continue  #299 (line in Coconut source)
                else:  #299 (line in Coconut source)
                    return _coconut_tail_call_of(_split_at)(0, taken, _end)  #299 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #300 (line in Coconut source)
            return _coconut_tail_call_of((bind))(found, _coconut_lambda_partial(maybe,  #301 (line in Coconut source)
                _split_at(0, taken, _end), lambda x: _split_at(n - 1, (x[0], taken), x[1])))  #302 (line in Coconut source)
        return None  #291 (line in Coconut source)




_coconut_recursive_func_0 = _split_at  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_at)  #291 (line in Coconut source)


# Making lists:
def cons(x: T.Any, xs: T.Any) -> ListT[T.Any, T.Any]:  #309 (line in Coconut source)
    """
    cons :: Monad m => a -> ListT m a -> ListT m a
    """  #312 (line in Coconut source)
    return ListT(pure(Just((x, xs))))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def fromFoldable(xs: T.Any) -> ListT[T.Any, T.Any]:  #316 (line in Coconut source)
    """
    fromFoldable :: (Monad m, Foldable f) => f a -> ListT m a
    -- (elements are only taken from xs as they're needed)
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_from)(reiterable(_toList(xs)))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFoldable)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _from(xs: T.Any) -> ListT[T.Any, T.Any]:  #324 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: _from_iterator(iter(xs)))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from)  #324 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _from_iterator(it: T.Iterator[T.Any]) -> T.Any:  #327 (line in Coconut source)
    _coconut_case_match_to_5 = tuple(_coconut_iter_getitem(it, _coconut.slice(None, 1)))  #328 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #329 (line in Coconut source)
    if TYPE_CHECKING:  #329 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #329 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #329 (line in Coconut source)
        x = _coconut.unmatched  #329 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 1):  #329 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_5[0]  #329 (line in Coconut source)
        _coconut_case_match_check_5 = True  #329 (line in Coconut source)
    if _coconut_case_match_check_5:  #329 (line in Coconut source)
        x = _coconut_match_set_name_x  #329 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #329 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #329 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just((x, ListT(_Later(memoize()(lambda: _from_iterator(it)))))))  #330 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #331 (line in Coconut source)
        return _coconut_tail_call_of(pure)(nothing)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_iterator)  #327 (line in Coconut source)


def fromMVar(var: MVar[T.Any]) -> ListT[T.Any, T.Any]:  #335 (line in Coconut source)
    """
    fromMVar :: MonadIO m => MVar (Maybe a) -> ListT m a
    -- what's put in var, until that's Nothing
    """  #339 (line in Coconut source)
    return ListT((fmap)(_coconut_lambda_partial(fmap, lambda x: (x, fromMVar(var))), liftIO(takeMVar(var))))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMVar)  #335 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], seed: T.Any) -> ListT[T.Any, T.Any]:  #343 (line in Coconut source)
    """
    unfold :: Monad m => (b -> Maybe (a, b)) -> b -> ListT m a
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(unfoldM)(_coconut_base_compose(func, (pure, 0, False)), seed)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #343 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def unfoldM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> ListT[T.Any, T.Any]:  #350 (line in Coconut source)
    """
    unfoldM :: Monad m => (b -> m (Maybe (a, b))) -> b -> ListT m a
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(  #354 (line in Coconut source)
        lambda: (fmap)(_coconut_lambda_partial(fmap, lambda found: (found[0], unfoldM(func, found[1]))), func(seed)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #350 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def repeat(x: T.Any) -> ListT[T.Any, T.Any]:  #359 (line in Coconut source)
    """
    repeat :: Monad m => a -> ListT m a
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: pure(Just((x, repeat(x)))))  #363 (line in Coconut source)


# Changing lists, which only does anything once they're run:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #359 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def traverse(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> ListT[T.Any, T.Any]:  #369 (line in Coconut source)
    """
    traverse :: Monad m => (a -> m b) -> ListT m a -> ListT m b
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(_along)(lambda x, rest: (fmap)(lambda y: Just((y, rest)), func(x)), _coconut_partial(traverse, func), xs)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def take(n: int, xs: T.Any) -> ListT[T.Any, T.Any]:  #376 (line in Coconut source)
    """
    take :: Monad m => Int -> ListT m a -> ListT m a
    """  #379 (line in Coconut source)
    if n <= 0:  #380 (line in Coconut source)
        return _end  #380 (line in Coconut source)
    return _coconut_tail_call_of(_along)(lambda x, rest: pure(Just((x, rest))), _coconut_partial(take, n - 1), xs)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def drop(n: int, xs: T.Any) -> ListT[T.Any, T.Any]:  #383 (line in Coconut source)
    """
    drop :: Monad m => Int -> ListT m a -> ListT m a
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(lambda: _dropped(n, xs))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #383 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _dropped(n: int, xs: T.Any) -> T.Any:  #390 (line in Coconut source)
    while True:  #390 (line in Coconut source)
        if n <= 0:  #391 (line in Coconut source)
            return _coconut_tail_call_of(uncons)(xs)  #392 (line in Coconut source)
        found = uncons(xs)  #393 (line in Coconut source)
        _coconut_case_match_to_6 = found  #394 (line in Coconut source)
        if not TYPE_CHECKING:  #395 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_sentinel  #395 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #395 (line in Coconut source)
        if not TYPE_CHECKING:  #395 (line in Coconut source)
            _coconut_case_fact_5 = _coconut.isinstance(_coconut_case_match_to_6, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))  #395 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_5:  #395 (line in Coconut source)
            if TYPE_CHECKING:  #395 (line in Coconut source)
                _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #395 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #395 (line in Coconut source)
                rest = _coconut.unmatched  #395 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_6, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #395 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_6, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
                if _coconut_match_temp_27 is not None:  #395 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27[0]  #395 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #395 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Just, 'Just', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #395 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #395 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 2):  #395 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_30[1]  #395 (line in Coconut source)
                                _coconut_case_match_check_6 = True  #395 (line in Coconut source)
            if _coconut_case_match_check_6:  #395 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #395 (line in Coconut source)
            if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #395 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Pure(Just((_, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #395 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #395 (line in Coconut source)
            try:  #396 (line in Coconut source)
                _coconut_tre_check_0 = _dropped is _coconut_recursive_func_1  #396 (line in Coconut source)
            except _coconut.NameError:  #396 (line in Coconut source)
                _coconut_tre_check_0 = False  #396 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #396 (line in Coconut source)
                (n, xs,) = (n - 1, rest,)  #396 (line in Coconut source)
                continue  #396 (line in Coconut source)
            else:  #396 (line in Coconut source)
                return _coconut_tail_call_of(_dropped)(n - 1, rest)  #396 (line in Coconut source)

        if _coconut_case_match_check_6 is False:  #397 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5:  #397 (line in Coconut source)
                if TYPE_CHECKING:  #397 (line in Coconut source)
                    _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #397 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_6, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #397 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_6, Pure, 'Pure', 1) if TYPE_CHECKING or _coconut_match_temp_27 is not _coconut_case_match_to_6 else _coconut_case_match_to_6  # type: _coconut_matched_fields  #397 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #397 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #397 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #397 (line in Coconut source)
                return _coconut_tail_call_of(pure)(nothing)  #398 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #399 (line in Coconut source)
            return _coconut_tail_call_of((bind))(found, _coconut_lambda_partial(maybe, pure(nothing), lambda x: _dropped(n - 1, x[1])))  #400 (line in Coconut source)
        return None  #390 (line in Coconut source)

_coconut_recursive_func_1 = _dropped  #390 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dropped)  #390 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def slice(n: int, xs: T.Any) -> ListT[T.Any, T.Any]:  #403 (line in Coconut source)
    """
    slice :: Monad m => Int -> ListT m a -> ListT m [a]
    -- in lists of n elements, the last of which can be shorter
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(_delay)(  #408 (line in Coconut source)
        lambda: (fmap)(  #409 (line in Coconut source)
            lambda found: Just((found[0], slice(n, found[1]))) if found[0] else nothing,  #410 (line in Coconut source)
        splitAt(n, xs)))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #403 (line in Coconut source)


__all__ = [  #415 (line in Coconut source)
    "ListT",  #416 (line in Coconut source)
    "uncons",  #417 (line in Coconut source)
    "head",  #418 (line in Coconut source)
    "tail",  #419 (line in Coconut source)
    "null",  #420 (line in Coconut source)
    "alternate",  #421 (line in Coconut source)
    "alternateHoisting",  #422 (line in Coconut source)
    "fold",  #423 (line in Coconut source)
    "foldMaybe",  #424 (line in Coconut source)
    "applyFoldM",  #425 (line in Coconut source)
    "toList",  #426 (line in Coconut source)
    "toReverseList",  #427 (line in Coconut source)
    "traverse_",  #428 (line in Coconut source)
    "splitAt",  #429 (line in Coconut source)
    "cons",  #430 (line in Coconut source)
    "fromFoldable",  #431 (line in Coconut source)
    "fromMVar",  #432 (line in Coconut source)
    "unfold",  #433 (line in Coconut source)
    "unfoldM",  #434 (line in Coconut source)
    "repeat",  #435 (line in Coconut source)
    "traverse",  #436 (line in Coconut source)
    "take",  #437 (line in Coconut source)
    "drop",  #438 (line in Coconut source)
    "slice"]  #439 (line in Coconut source)
