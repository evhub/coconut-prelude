#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fe7919a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Sequence/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Sequence: finite sequences, from Haskell's containers.

Seq is a Coconut data type with a starred field, data Seq(*items), so a
Seq is itself the tuple of its elements: Seq(1, 2, 3) has length 3, can
be indexed and sliced, and matches patterns like Seq(x, *rest). It is
shown as "fromList [1,2,3]".

Haskell's x <| s and s |> x (Coconut uses <| and |> for pipes) are
cons(x, s) and snoc(s, x), and the patterns x :<| s, s :|> x, and Empty are
Seq(x, *s), Seq(*s, x), and Seq(). Haskell's Seq is
a finger tree; this one is a tuple, so operations at the ends copy it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
import builtins as _builtins  #16 (line in Coconut source)

from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.base.types import Ordering  #18 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import mconcat  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.show import showsPrec  #21 (line in Coconut source)
from prelude.Data.List import sortBy as _list_sortBy  #22 (line in Coconut source)
from prelude.Data.List import unfoldr as _list_unfoldr  #22 (line in Coconut source)
from prelude.Data.Array import Array  #23 (line in Coconut source)
from prelude.Data.Array import elems  #23 (line in Coconut source)
import prelude.Data.List as _L  #24 (line in Coconut source)


A = T.TypeVar("A")  #27 (line in Coconut source)
B = T.TypeVar("B")  #28 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Seq(_coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ()  #31 (line in Coconut source)
        def __new__(cls, *items: '_coconut_typevar_A_0'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def items(self) -> '_coconut.typing.Tuple[_coconut_typevar_A_0, ...]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Seq(_coconut.NamedTuple("Seq", [("items", '_coconut.typing.Tuple[_coconut_typevar_A_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
    _coconut_data_fields_Seq.items = _coconut.data_star_field_getter(0, "items")  #31 (line in Coconut source)
class Seq(_coconut_data_fields_Seq[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data Seq a
    -- Seq(x, y, z) is the sequence [x, y, z]; use fromList for iterables
    """  #35 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_starred = True  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        __match_args__ = ()  #31 (line in Coconut source)

    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        items: _coconut.typing.Tuple[_coconut_typevar_A_0, ...]  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #31 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #31 (line in Coconut source)
        __iter_getitem__ = None  #31 (line in Coconut source)
    def __new__(cls, *items: _coconut_typevar_A_0):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, items)  #31 (line in Coconut source)
    _coconut_data_star_field = "items"  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        def __repr__(self):  #31 (line in Coconut source)
            return self.__class__.__name__ + "(*items=%r)" % (_coconut_tuple_getitem(self, _coconut_all_fields),)  #31 (line in Coconut source)
        @_coconut.classmethod  #31 (line in Coconut source)
        def _make(cls, iterable, *, new=_coconut.tuple.__new__, len=None):  #31 (line in Coconut source)
            return new(cls, iterable)  #31 (line in Coconut source)
        def _asdict(self):  #31 (line in Coconut source)
            return _coconut.OrderedDict([("items", _coconut_tuple_getitem(self, _coconut_all_fields))])  #31 (line in Coconut source)
        def _replace(_self, **kwds):  #31 (line in Coconut source)
            result = _self._make(kwds.pop("items", _coconut_tuple_getitem(_self, _coconut_all_fields)))  #31 (line in Coconut source)
            if kwds:  #31 (line in Coconut source)
                raise _coconut.TypeError("Got unexpected field names: " + _coconut.repr(_coconut.list(kwds)))  #31 (line in Coconut source)
            return result  #31 (line in Coconut source)

    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #37 (line in Coconut source)
        return list(self)  #37 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Seq[_coconut_typevar_B_0]:  #39 (line in Coconut source)
        return Seq(*map(func, self))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __pure__(x: T.Any) -> Seq[T.Any]:  #42 (line in Coconut source)
        return Seq(x)  #42 (line in Coconut source)


    def __bind__(  #44 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #45 (line in Coconut source)
        Seq[_coconut_typevar_B_1]]) -> Seq[_coconut_typevar_B_1]:  #44 (line in Coconut source)
        return Seq(  #44 (line in Coconut source)
            *(y for x in self for y in func(x)))  #45 (line in Coconut source)


    def __mappend__(self, other: Seq[_coconut_typevar_B_2]) -> Seq[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #48 (line in Coconut source)
        return Seq(*self, *other)  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __mempty__() -> Seq[T.Any]:  #51 (line in Coconut source)
        return Seq()  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __empty__() -> Seq[T.Any]:  #54 (line in Coconut source)
        return Seq()  #54 (line in Coconut source)


    def __alt__(self, other: Seq[_coconut_typevar_B_3]) -> Seq[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #56 (line in Coconut source)
        return Seq(*self, *other)  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #58 (line in Coconut source)
            fromList, traverse(func, list(self)))  #59 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> Seq[T.Any]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #63 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #65 (line in Coconut source)
        _coconut_where_inner_0 = "fromList " + showsPrec(11, list(self))("")  #67 (line in Coconut source)


        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #66 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #67 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)
class _coconut_union_ViewL(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #70 (line in Coconut source)
    """
    data ViewL a = EmptyL | a :< Seq a
    -- the view of a sequence from its left end
    """  #74 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any]]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('EmptyL', 'ConsL')  #70 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ViewL = _coconut.class_named(_coconut_py_str('ViewL'))(_coconut_union_ViewL)  #70 (line in Coconut source)
class EmptyL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut.collections.namedtuple("EmptyL", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.Tuple['_coconut_typevar_A_1', 'Seq[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #76 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #76 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_1', tail: 'Seq[_coconut_typevar_A_1]'):  #76 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_1':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def tail(self) -> 'Seq[_coconut_typevar_A_1]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.NamedTuple("ConsL", [("head", '_coconut_typevar_A_1'), ("tail", 'Seq[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class ConsL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut_data_fields_ConsL[_coconut_typevar_A_1], _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        head: _coconut_typevar_A_1  #76 (line in Coconut source)
        tail: Seq[_coconut_typevar_A_1]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #76 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    ViewL: _coconut.typing.TypeAlias = _coconut.typing.Union[EmptyL[_coconut_typevar_A_1], ConsL[_coconut_typevar_A_1]]  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_ViewL.__union_variants__ = (EmptyL, ConsL)  #70 (line in Coconut source)
    _coconut_union_ViewL.__union__ = _coconut_union_ViewL  #70 (line in Coconut source)
    ViewL = _coconut_union_ViewL  #70 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)
class _coconut_union_ViewR(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #79 (line in Coconut source)
    """
    data ViewR a = EmptyR | Seq a :> a
    -- the view of a sequence from its right end
    """  #83 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any]], ...]]'  #79 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any]]]'  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        _coconut_union_variants = ('EmptyR', 'SnocR')  #79 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ViewR = _coconut.class_named(_coconut_py_str('ViewR'))(_coconut_union_ViewR)  #79 (line in Coconut source)
class EmptyR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut.collections.namedtuple("EmptyR", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.Tuple['Seq[_coconut_typevar_A_2]', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #85 (line in Coconut source)
        __match_args__ = ('init', 'last')  #85 (line in Coconut source)
        def __new__(cls, init: 'Seq[_coconut_typevar_A_2]', last: '_coconut_typevar_A_2'):  #85 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def init(self) -> 'Seq[_coconut_typevar_A_2]':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def last(self) -> '_coconut_typevar_A_2':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.NamedTuple("SnocR", [("init", 'Seq[_coconut_typevar_A_2]'), ("last", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #85 (line in Coconut source)
        __slots__ = ()  #85 (line in Coconut source)
class SnocR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut_data_fields_SnocR[_coconut_typevar_A_2], _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('init', 'last')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        init: Seq[_coconut_typevar_A_2]  #85 (line in Coconut source)
        last: _coconut_typevar_A_2  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (init, last,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('init', 'last'))  #85 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    ViewR: _coconut.typing.TypeAlias = _coconut.typing.Union[EmptyR[_coconut_typevar_A_2], SnocR[_coconut_typevar_A_2]]  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _coconut_union_ViewR.__union_variants__ = (EmptyR, SnocR)  #79 (line in Coconut source)
    _coconut_union_ViewR.__union__ = _coconut_union_ViewR  #79 (line in Coconut source)
    ViewR = _coconut_union_ViewR  #79 (line in Coconut source)

empty: Seq[T.Any] = Seq()  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


def singleton(x: A) -> Seq[A]:  #91 (line in Coconut source)
    """
    singleton :: a -> Seq a
    """  #94 (line in Coconut source)
    return Seq(x)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #91 (line in Coconut source)


def fromList(xs: _coconut.typing.Iterable[A]) -> Seq[A]:  #98 (line in Coconut source)
    """
    fromList :: [a] -> Seq a
    """  #101 (line in Coconut source)
    return Seq(*xs)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #98 (line in Coconut source)


def fromFunction(n: int, func: _coconut.typing.Callable[[int], A]) -> Seq[A]:  #105 (line in Coconut source)
    """
    fromFunction :: Int -> (Int -> a) -> Seq a
    """  #108 (line in Coconut source)
    return Seq(*map(func, range(n)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunction)  #105 (line in Coconut source)


def replicate(n: int, x: A) -> Seq[A]:  #112 (line in Coconut source)
    """
    replicate :: Int -> a -> Seq a
    """  #115 (line in Coconut source)
    return Seq(*(x,) * max(n, 0))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #112 (line in Coconut source)


def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> Seq[A]:  #119 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> Seq a
    """  #122 (line in Coconut source)
    return Seq(*_coconut_iter_getitem(iterate(func, x), _coconut.slice(None, max(n, 0))))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Seq[A]:  #126 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> Seq a
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_list_unfoldr(func, seed))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #126 (line in Coconut source)


def cons(x: A, s: Seq[A]) -> Seq[A]:  #133 (line in Coconut source)
    """
    (<|) :: a -> Seq a -> Seq a
    """  #136 (line in Coconut source)
    return Seq(x, *s)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #133 (line in Coconut source)


def snoc(s: Seq[A], x: A) -> Seq[A]:  #140 (line in Coconut source)
    """
    (|>) :: Seq a -> a -> Seq a
    """  #143 (line in Coconut source)
    return Seq(*s, x)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #140 (line in Coconut source)


def append(s: Seq[A], t: Seq[A]) -> Seq[A]:  #147 (line in Coconut source)
    """
    (><) :: Seq a -> Seq a -> Seq a
    """  #150 (line in Coconut source)
    return Seq(*s, *t)  #151 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #147 (line in Coconut source)


_coconut_op_U3e_U3c = append  #156 (line in Coconut source)


def null(s: Seq[T.Any]) -> bool:  #159 (line in Coconut source)
    """
    null :: Seq a -> Bool
    """  #162 (line in Coconut source)
    return not s  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #159 (line in Coconut source)


def length(s: Seq[T.Any]) -> int:  #166 (line in Coconut source)
    """
    length :: Seq a -> Int
    """  #169 (line in Coconut source)
    return len(s)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #166 (line in Coconut source)


def viewl(s: Seq[A]) -> ViewL[A]:  #173 (line in Coconut source)
    """
    viewl :: Seq a -> ViewL a
    """  #176 (line in Coconut source)
    return ConsL(s[0], fromList(s[1:])) if s else EmptyL()  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewl)  #173 (line in Coconut source)


def viewr(s: Seq[A]) -> ViewR[A]:  #180 (line in Coconut source)
    """
    viewr :: Seq a -> ViewR a
    """  #183 (line in Coconut source)
    return SnocR(fromList(s[:-1]), s[-1]) if s else EmptyR()  #184 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewr)  #180 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def lookup(i: int, s: Seq[A]) -> Maybe[A]:  #190 (line in Coconut source)
    """
    lookup :: Int -> Seq a -> Maybe a
    """  #193 (line in Coconut source)
    if 0 <= i < len(s):  #194 (line in Coconut source)
        return _coconut_tail_call_of(Just)(s[i])  #194 (line in Coconut source)
    return nothing  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #190 (line in Coconut source)


def index(s: Seq[A], i: int) -> A:  #197 (line in Coconut source)
    """
    index :: Seq a -> Int -> a
    -- raises IndexError if i is out of range
    """  #201 (line in Coconut source)
    return s[i] if 0 <= i < len(s) else s[len(s)]  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #197 (line in Coconut source)


def adjust(func: _coconut.typing.Callable[[A], A], i: int, s: Seq[A]) -> Seq[A]:  #205 (line in Coconut source)
    """
    adjust :: (a -> a) -> Int -> Seq a -> Seq a
    -- s is unchanged if i is out of range
    """  #209 (line in Coconut source)
    return Seq(*s[:i], func(s[i]), *s[i + 1:]) if 0 <= i < len(s) else s  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #205 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def update(i: int, x: A, s: Seq[A]) -> Seq[A]:  #213 (line in Coconut source)
    """
    update :: Int -> a -> Seq a -> Seq a
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(const(x), i, s)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #213 (line in Coconut source)


def insertAt(i: int, x: A, s: Seq[A]) -> Seq[A]:  #220 (line in Coconut source)
    """
    insertAt :: Int -> a -> Seq a -> Seq a
    -- i is clamped to the sequence's bounds
    """  #224 (line in Coconut source)
    _coconut_where_j_0 = min(max(i, 0), len(s))  #226 (line in Coconut source)


    return Seq(*s[:_coconut_where_j_0], x, *s[_coconut_where_j_0:])  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertAt)  #220 (line in Coconut source)


def deleteAt(i: int, s: Seq[A]) -> Seq[A]:  #229 (line in Coconut source)
    """
    deleteAt :: Int -> Seq a -> Seq a
    """  #232 (line in Coconut source)
    return Seq(*s[:i], *s[i + 1:]) if 0 <= i < len(s) else s  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def take(n: int, s: Seq[A]) -> Seq[A]:  #236 (line in Coconut source)
    """
    take :: Int -> Seq a -> Seq a
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[:max(n, 0)])  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def drop(n: int, s: Seq[A]) -> Seq[A]:  #243 (line in Coconut source)
    """
    drop :: Int -> Seq a -> Seq a
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[max(n, 0):])  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #243 (line in Coconut source)


def splitAt(n: int, s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #250 (line in Coconut source)
    """
    splitAt :: Int -> Seq a -> (Seq a, Seq a)
    """  #253 (line in Coconut source)
    return (take(n, s), drop(n, s))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def takeR(n: int, s: Seq[A]) -> Seq[A]:  #257 (line in Coconut source)
    """
    takeR :: Int -> Seq a -> Seq a
    -- the last n elements
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(drop)(len(s) - max(n, 0), s)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeR)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def dropR(n: int, s: Seq[A]) -> Seq[A]:  #265 (line in Coconut source)
    """
    dropR :: Int -> Seq a -> Seq a
    -- all but the last n elements
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(take)(len(s) - max(n, 0), s)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropR)  #265 (line in Coconut source)


def splitAtR(n: int, s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #273 (line in Coconut source)
    """
    splitAtR :: Int -> Seq a -> (Seq a, Seq a)
    """  #276 (line in Coconut source)
    return (dropR(n, s), takeR(n, s))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAtR)  #273 (line in Coconut source)


def chunksOf(n: int, s: Seq[A]) -> Seq[Seq[A]]:  #280 (line in Coconut source)
    """
    chunksOf :: Int -> Seq a -> Seq (Seq a)
    """  #283 (line in Coconut source)
    return Seq(*(fromList(s[i:i + n]) for i in range(0, len(s), n)))  #284 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #280 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def reverse(s: Seq[A]) -> Seq[A]:  #290 (line in Coconut source)
    """
    reverse :: Seq a -> Seq a
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[::-1])  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #290 (line in Coconut source)


def intersperse(sep: A, s: Seq[A]) -> Seq[A]:  #297 (line in Coconut source)
    """
    intersperse :: a -> Seq a -> Seq a
    """  #300 (line in Coconut source)
    return Seq(*(y for i, x in enumerate(s) for y in ((sep, x) if i else (x,))))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #297 (line in Coconut source)


def mapWithIndex(func: _coconut.typing.Callable[[int, A], B], s: Seq[A]) -> Seq[B]:  #304 (line in Coconut source)
    """
    mapWithIndex :: (Int -> a -> b) -> Seq a -> Seq b
    """  #307 (line in Coconut source)
    return Seq(*(func(i, x) for i, x in enumerate(s)))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithIndex)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def traverseWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #311 (line in Coconut source)
    """
    traverseWithIndex :: Applicative f => (Int -> a -> f b) -> Seq a -> f (Seq b)
    """  #314 (line in Coconut source)
    if TYPE_CHECKING:  #315 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #315 (line in Coconut source)
    else:  #315 (line in Coconut source)
        @_coconut_tco  #315 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #315 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #315 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #315 (line in Coconut source)
                i = _coconut.unmatched  #315 (line in Coconut source)
                x = _coconut.unmatched  #315 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #315 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #315 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #315 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #315 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #315 (line in Coconut source)
            if _coconut_match_kwargs:  #315 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)
            i = _coconut_match_set_name_i  #315 (line in Coconut source)
            x = _coconut_match_set_name_x  #315 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #315 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #315 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #315 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(fromList, traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(enumerate(s))))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithIndex)  #311 (line in Coconut source)


def foldlWithIndex(func: _coconut.typing.Callable[[B, int, A], B], init: B, s: Seq[A]) -> B:  #318 (line in Coconut source)
    """
    foldlWithIndex :: (b -> Int -> a -> b) -> b -> Seq a -> b
    """  #321 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(s), init)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithIndex)  #318 (line in Coconut source)


def foldrWithIndex(func: _coconut.typing.Callable[[int, A, B], B], init: B, s: Seq[A]) -> B:  #325 (line in Coconut source)
    """
    foldrWithIndex :: (Int -> a -> b -> b) -> b -> Seq a -> b
    """  #328 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), reversed(list(enumerate(s))), init)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithIndex)  #325 (line in Coconut source)


def filter_(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #332 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Seq a -> Seq a
    """  #335 (line in Coconut source)
    return Seq(*_builtins.filter(pred, s))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter_)  #332 (line in Coconut source)


def mapMaybe(func: _coconut.typing.Callable[[A], Maybe[B]], s: Seq[A]) -> Seq[B]:  #339 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Seq a -> Seq b
    """  #342 (line in Coconut source)
    return Seq(*(y.x for y in map(func, s) if (isinstance)(y, Just)))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #339 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #346 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #349 (line in Coconut source)
    return (filter_(pred, s), filter_(lambda x: not pred(x), s))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #346 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, s: Seq[A]) -> Seq[B]:  #353 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> Seq a -> Seq b
    """  #356 (line in Coconut source)
    return Seq(*scan(func, s, init))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #353 (line in Coconut source)


def tails(s: Seq[A]) -> Seq[Seq[A]]:  #360 (line in Coconut source)
    """
    tails :: Seq a -> Seq (Seq a)
    """  #363 (line in Coconut source)
    return Seq(*(fromList(s[i:]) for i in range(len(s) + 1)))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #360 (line in Coconut source)


def inits(s: Seq[A]) -> Seq[Seq[A]]:  #367 (line in Coconut source)
    """
    inits :: Seq a -> Seq (Seq a)
    """  #370 (line in Coconut source)
    return Seq(*(fromList(s[:i]) for i in range(len(s) + 1)))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #367 (line in Coconut source)


def takeWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #374 (line in Coconut source)
    """
    takeWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #377 (line in Coconut source)
    return Seq(*takewhile(pred, s))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileL)  #374 (line in Coconut source)


def dropWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #381 (line in Coconut source)
    """
    dropWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #384 (line in Coconut source)
    return Seq(*dropwhile(pred, s))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileL)  #381 (line in Coconut source)


def takeWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #388 (line in Coconut source)
    """
    takeWhileR :: (a -> Bool) -> Seq a -> Seq a
    -- the longest suffix whose elements satisfy pred (in reverse order,
    --  as in Haskell)
    """  #393 (line in Coconut source)
    return Seq(*takewhile(pred, s[::-1]))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileR)  #388 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def dropWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #397 (line in Coconut source)
    """
    dropWhileR :: (a -> Bool) -> Seq a -> Seq a
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(reverse)(Seq(*dropwhile(pred, s[::-1])))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileR)  #397 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def spanl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #404 (line in Coconut source)
    """
    spanl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(takeWhileL(pred, s)), s)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanl)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def breakl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #411 (line in Coconut source)
    """
    breakl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(spanl)(lambda x: not pred(x), s)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakl)  #411 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def elemIndexL(x: A, s: Seq[A]) -> Maybe[int]:  #418 (line in Coconut source)
    """
    elemIndexL :: Eq a => a -> Seq a -> Maybe Int
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(findIndexL)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexL)  #418 (line in Coconut source)


def findIndexL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #425 (line in Coconut source)
    """
    findIndexL :: (a -> Bool) -> Seq a -> Maybe Int
    """  #428 (line in Coconut source)
    return next((Just(i) for i, x in enumerate(s) if pred(x)), nothing)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexL)  #425 (line in Coconut source)


def elemIndicesL(x: A, s: Seq[A]) -> T.List[int]:  #432 (line in Coconut source)
    """
    elemIndicesL :: Eq a => a -> Seq a -> [Int]
    """  #435 (line in Coconut source)
    return [i for i, y in enumerate(s) if y == x]  #436 (line in Coconut source)


# Sorting and zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesL)  #432 (line in Coconut source)


def sort(s: Seq[A]) -> Seq[A]:  #442 (line in Coconut source)
    """
    sort :: Ord a => Seq a -> Seq a
    """  #445 (line in Coconut source)
    return Seq(*sorted(s))  # type: ignore  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #442 (line in Coconut source)


def sortBy(cmp: _coconut.typing.Callable[[A, A], Ordering], s: Seq[A]) -> Seq[A]:  #449 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> Seq a -> Seq a
    """  #452 (line in Coconut source)
    return Seq(*_list_sortBy(cmp, list(s)))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #449 (line in Coconut source)


def sortOn(key: _coconut.typing.Callable[[A], T.Any], s: Seq[A]) -> Seq[A]:  #456 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> Seq a -> Seq a
    """  #459 (line in Coconut source)
    return Seq(*sorted(s, key=key))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #456 (line in Coconut source)


unstableSort = sort  #463 (line in Coconut source)
unstableSortBy = sortBy  #464 (line in Coconut source)
unstableSortOn = sortOn  #465 (line in Coconut source)


def zip_(s: Seq[A], t: Seq[B]) -> Seq[(_coconut.typing.Tuple[A, B])]:  #468 (line in Coconut source)
    """
    zip :: Seq a -> Seq b -> Seq (a, b)
    """  #471 (line in Coconut source)
    return Seq(*zip(s, t))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip_)  #468 (line in Coconut source)


def zipWith(func: _coconut.typing.Callable[[A, B], T.Any], s: Seq[A], t: Seq[B]) -> Seq[T.Any]:  #475 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> Seq a -> Seq b -> Seq c
    """  #478 (line in Coconut source)
    return Seq(*map(func, s, t))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #475 (line in Coconut source)


def unzip(s: Seq[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Seq[A], Seq[B]]):  #482 (line in Coconut source)
    """
    unzip :: Seq (a, b) -> (Seq a, Seq b)
    """  #485 (line in Coconut source)
    return (Seq(*(a for a, _ in s)), Seq(*(b for _, b in s)))  #486 (line in Coconut source)


# More of containers' API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #482 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def replicateA(n: int, action: T.Any) -> T.Any:  #492 (line in Coconut source)
    """
    replicateA :: Applicative f => Int -> f a -> f (Seq a)
    """  #495 (line in Coconut source)
    from prelude.Control.Monad import replicateM as _replicateM  #496 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, _replicateM(n, action))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateA)  #492 (line in Coconut source)


replicateM = replicateA  #500 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def cycleTaking(n: int, s: Seq[A]) -> Seq[A]:  #503 (line in Coconut source)
    """
    cycleTaking :: Int -> Seq a -> Seq a
    -- the first n elements of s repeated forever
    """  #507 (line in Coconut source)
    if s:  #508 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(_coconut_iter_getitem(cycle(s), _coconut.slice(None, max(n, 0))))  #508 (line in Coconut source)
    return s  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycleTaking)  #503 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def unfoldl(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[B, A])]], seed: B) -> Seq[A]:  #511 (line in Coconut source)
    """
    unfoldl :: (b -> Maybe (b, a)) -> b -> Seq a
    -- unfoldr's mirror image, which builds the sequence from the right
    """  #515 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #516 (line in Coconut source)
        if TYPE_CHECKING:  #516 (line in Coconut source)
            b = _coconut.typing.cast(_coconut.typing.Any, None)  #517 (line in Coconut source)
        else:  #516 (line in Coconut source)
            try: b = _coconut_lambda_locals_0['b'] if 'b' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #516 (line in Coconut source)
            except _coconut.NameError: pass  #516 (line in Coconut source)
        if TYPE_CHECKING:  #516 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((a, b2)) for [b2, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #517 (line in Coconut source)
        else:  #516 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #516 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)
                if TYPE_CHECKING:  #516 (line in Coconut source)
                    _coconut_match_set_name_b2 = _coconut.unmatched  #516 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut.unmatched  #516 (line in Coconut source)
                    b2 = _coconut.unmatched  #517 (line in Coconut source)
                    a = _coconut.unmatched  #517 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #516 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #516 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((b2, a))', _coconut_match_args, _coconut_match_kwargs)  #516 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #516 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #516 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((b2, a))', _coconut_match_args, _coconut_match_kwargs)  #516 (line in Coconut source)
                _coconut_match_set_name_b2 = _coconut_match_temp_1[0]  #516 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1[1]  #516 (line in Coconut source)
                if _coconut_match_kwargs:  #516 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((b2, a))', _coconut_match_args, _coconut_match_kwargs)  #516 (line in Coconut source)
                b2 = _coconut_match_set_name_b2  #516 (line in Coconut source)
                a = _coconut_match_set_name_a  #516 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #516 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((b2, a))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #516 (line in Coconut source)
                return (a, b2)  #517 (line in Coconut source)

        return _coconut_lambda_1  #516 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(  #516 (line in Coconut source)
        (reversed)(  #519 (line in Coconut source)
        (list)(  #518 (line in Coconut source)
        _list_unfoldr(lambda b: fmap((((lambda _coconut_lambda_arg_0: ([((a, b2)) for [b2, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: b, ))))), func(b)), seed))))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldl)  #511 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[A, A], A], s: Seq[A]) -> Seq[A]:  #524 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> Seq a -> Seq a
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanl1(func, list(s)))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #524 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, s: Seq[A]) -> Seq[B]:  #531 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> Seq a -> Seq b
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanr(func, init, list(s)))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #531 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[A, A], A], s: Seq[A]) -> Seq[A]:  #538 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> Seq a -> Seq a
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanr1(func, list(s)))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #538 (line in Coconut source)


def spanr(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #545 (line in Coconut source)
    """
    spanr :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    -- takeWhileR and dropWhileR
    """  #549 (line in Coconut source)
    return (takeWhileR(pred, s), dropWhileR(pred, s))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanr)  #545 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def breakr(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #553 (line in Coconut source)
    """
    breakr :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(spanr)(lambda x: not pred(x), s)  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakr)  #553 (line in Coconut source)


adjust_ = adjust  # adjust' (evaluation is already strict)  #560 (line in Coconut source)


def findIndicesL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> T.List[int]:  #563 (line in Coconut source)
    """
    findIndicesL :: (a -> Bool) -> Seq a -> [Int]
    """  #566 (line in Coconut source)
    return [i for i, x in enumerate(s) if pred(x)]  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesL)  #563 (line in Coconut source)


def findIndicesR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> T.List[int]:  #570 (line in Coconut source)
    """
    findIndicesR :: (a -> Bool) -> Seq a -> [Int]
    -- from the right
    """  #574 (line in Coconut source)
    return findIndicesL(pred, s)[::-1]  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesR)  #570 (line in Coconut source)


def findIndexR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #578 (line in Coconut source)
    """
    findIndexR :: (a -> Bool) -> Seq a -> Maybe Int
    -- the last index whose element satisfies pred
    """  #582 (line in Coconut source)
    return (lambda ixs: Just(ixs[0]) if ixs else nothing)(findIndicesR(pred, s))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexR)  #578 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def elemIndexR(x: A, s: Seq[A]) -> Maybe[int]:  #586 (line in Coconut source)
    """
    elemIndexR :: Eq a => a -> Seq a -> Maybe Int
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(findIndexR)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexR)  #586 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def elemIndicesR(x: A, s: Seq[A]) -> T.List[int]:  #593 (line in Coconut source)
    """
    elemIndicesR :: Eq a => a -> Seq a -> [Int]
    """  #596 (line in Coconut source)
    return _coconut_tail_call_of(findIndicesR)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesR)  #593 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def foldMapWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #600 (line in Coconut source)
    """
    foldMapWithIndex :: Monoid m => (Int -> a -> m) -> Seq a -> m
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([func(i, x) for i, x in enumerate(s)])  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithIndex)  #600 (line in Coconut source)


def zip3(s: Seq[A], t: Seq[B], u: Seq[T.Any]) -> Seq[(_coconut.typing.Tuple[A, B, T.Any])]:  #607 (line in Coconut source)
    """
    zip3 :: Seq a -> Seq b -> Seq c -> Seq (a, b, c)
    """  #610 (line in Coconut source)
    return Seq(*zip(s, t, u))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #607 (line in Coconut source)


def zipWith3(  #614 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B, T.Any], T.Any],  #615 (line in Coconut source)
    s: Seq[A],  #616 (line in Coconut source)
    t: Seq[B],  #617 (line in Coconut source)
    u: Seq[T.Any]  #618 (line in Coconut source)
    ) -> Seq[T.Any]:  #619 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> Seq a -> Seq b -> Seq c -> Seq d
    """  #622 (line in Coconut source)
    return Seq(*map(func, s, t, u))  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #614 (line in Coconut source)


def zip4(  #626 (line in Coconut source)
    s: Seq[A],  #627 (line in Coconut source)
    t: Seq[B],  #628 (line in Coconut source)
    u: Seq[T.Any],  #629 (line in Coconut source)
    v: Seq[T.Any]  #630 (line in Coconut source)
    ) -> Seq[(_coconut.typing.Tuple[A, B, T.Any, T.Any])]:  #631 (line in Coconut source)
    """
    zip4 :: Seq a -> Seq b -> Seq c -> Seq d -> Seq (a, b, c, d)
    """  #634 (line in Coconut source)
    return Seq(*zip(s, t, u, v))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip4)  #626 (line in Coconut source)


def zipWith4(  #638 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B, T.Any, T.Any], T.Any],  #639 (line in Coconut source)
    s: Seq[A],  #640 (line in Coconut source)
    t: Seq[B],  #641 (line in Coconut source)
    u: Seq[T.Any],  #642 (line in Coconut source)
    v: Seq[T.Any]  #643 (line in Coconut source)
    ) -> Seq[T.Any]:  #644 (line in Coconut source)
    """
    zipWith4 :: (a -> b -> c -> d -> e) -> Seq a -> Seq b -> Seq c -> Seq d -> Seq e
    """  #647 (line in Coconut source)
    return Seq(*map(func, s, t, u, v))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith4)  #638 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def fromArray(arr: Array[A]) -> Seq[A]:  #651 (line in Coconut source)
    """
    fromArray :: Ix i => Array i a -> Seq a
    """  #654 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(elems(arr))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArray)  #651 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def unzipWith(func: _coconut.typing.Callable[[A], (_coconut.typing.Tuple[T.Any, T.Any])], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[T.Any], Seq[T.Any]]):  #658 (line in Coconut source)
    """
    unzipWith :: (a -> (b, c)) -> Seq a -> (Seq b, Seq c)
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(unzip)(Seq(*map(func, s)))  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipWith)  #658 (line in Coconut source)


__all__ = [  #665 (line in Coconut source)
    "Seq",  #666 (line in Coconut source)
    "ViewL",  #667 (line in Coconut source)
    "EmptyL",  #668 (line in Coconut source)
    "ConsL",  #669 (line in Coconut source)
    "ViewR",  #670 (line in Coconut source)
    "EmptyR",  #671 (line in Coconut source)
    "SnocR",  #672 (line in Coconut source)
    "empty",  #673 (line in Coconut source)
    "singleton",  #674 (line in Coconut source)
    "fromList",  #675 (line in Coconut source)
    "fromFunction",  #676 (line in Coconut source)
    "replicate",  #677 (line in Coconut source)
    "iterateN",  #678 (line in Coconut source)
    "unfoldr",  #679 (line in Coconut source)
    "cons",  #680 (line in Coconut source)
    "snoc",  #681 (line in Coconut source)
    "append",  #682 (line in Coconut source)
    "null",  #683 (line in Coconut source)
    "length",  #684 (line in Coconut source)
    "viewl",  #685 (line in Coconut source)
    "viewr",  #686 (line in Coconut source)
    "lookup",  #687 (line in Coconut source)
    "index",  #688 (line in Coconut source)
    "adjust",  #689 (line in Coconut source)
    "update",  #690 (line in Coconut source)
    "insertAt",  #691 (line in Coconut source)
    "deleteAt",  #692 (line in Coconut source)
    "take",  #693 (line in Coconut source)
    "drop",  #694 (line in Coconut source)
    "splitAt",  #695 (line in Coconut source)
    "chunksOf",  #696 (line in Coconut source)
    "reverse",  #697 (line in Coconut source)
    "intersperse",  #698 (line in Coconut source)
    "mapWithIndex",  #699 (line in Coconut source)
    "traverseWithIndex",  #700 (line in Coconut source)
    "foldlWithIndex",  #701 (line in Coconut source)
    "foldrWithIndex",  #702 (line in Coconut source)
    "filter_",  #703 (line in Coconut source)
    "partition",  #704 (line in Coconut source)
    "scanl",  #705 (line in Coconut source)
    "tails",  #706 (line in Coconut source)
    "inits",  #707 (line in Coconut source)
    "takeWhileL",  #708 (line in Coconut source)
    "dropWhileL",  #709 (line in Coconut source)
    "takeWhileR",  #710 (line in Coconut source)
    "dropWhileR",  #711 (line in Coconut source)
    "spanl",  #712 (line in Coconut source)
    "breakl",  #713 (line in Coconut source)
    "elemIndexL",  #714 (line in Coconut source)
    "findIndexL",  #715 (line in Coconut source)
    "elemIndicesL",  #716 (line in Coconut source)
    "sort",  #717 (line in Coconut source)
    "sortBy",  #718 (line in Coconut source)
    "sortOn",  #719 (line in Coconut source)
    "unstableSort",  #720 (line in Coconut source)
    "unstableSortBy",  #721 (line in Coconut source)
    "zip_",  #722 (line in Coconut source)
    "zipWith",  #723 (line in Coconut source)
    "unzip",  #724 (line in Coconut source)
    "replicateA",  #725 (line in Coconut source)
    "replicateM",  #726 (line in Coconut source)
    "cycleTaking",  #727 (line in Coconut source)
    "unfoldl",  #728 (line in Coconut source)
    "scanl1",  #729 (line in Coconut source)
    "scanr",  #730 (line in Coconut source)
    "scanr1",  #731 (line in Coconut source)
    "spanr",  #732 (line in Coconut source)
    "breakr",  #733 (line in Coconut source)
    "adjust_",  #734 (line in Coconut source)
    "findIndicesL",  #735 (line in Coconut source)
    "findIndicesR",  #736 (line in Coconut source)
    "findIndexR",  #737 (line in Coconut source)
    "elemIndexR",  #738 (line in Coconut source)
    "elemIndicesR",  #739 (line in Coconut source)
    "foldMapWithIndex",  #740 (line in Coconut source)
    "zip3",  #741 (line in Coconut source)
    "zipWith3",  #742 (line in Coconut source)
    "unzipWith",  #743 (line in Coconut source)
    "takeR",  #744 (line in Coconut source)
    "dropR",  #745 (line in Coconut source)
    "splitAtR",  #746 (line in Coconut source)
    "mapMaybe",  #747 (line in Coconut source)
    "unstableSortOn",  #748 (line in Coconut source)
    "zip4",  #749 (line in Coconut source)
    "zipWith4",  #750 (line in Coconut source)
    "fromArray", "_coconut_op_U3e_U3c"]  #751 (line in Coconut source)
