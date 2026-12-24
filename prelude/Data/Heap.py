#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52dc7941

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Data/Heap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Heap (the heaps package): priority queues, with the smallest element first.

    heap = fromList([5, 3, 8])
    minimum(heap) == 3
    uncons(insert(1, heap)) == Just((1, heap))
    [task.payload for task in fromList([Entry(2, "eat"), Entry(1, "cook")])] == ["cook", "eat"]

Heaps are immutable. insert and union take O(log n) time, minimum O(1), and
deleteMin O(log n). (They're leftist heaps, where Haskell's are Brodal-Okasaki
heaps.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.foldable import traverse as _traverse  #17 (line in Coconut source)
from prelude.base.show import showParen  #18 (line in Coconut source)
from prelude.base.show import showString  #18 (line in Coconut source)
from prelude.base.show import showsPrec  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
import prelude.Data.List as _List  #20 (line in Coconut source)

_filter: T.Any = filter  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
_map: T.Any = map  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)

# (rank, x, left, right), where x is the smallest of its tree, and left has the
#  higher rank, so that following right only takes log n steps
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    _Tree = _coconut.TypeAliasType("_Tree", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, _coconut_typevar_A_0, T.Any, T.Any])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _Tree = _coconut_type_alias('_Tree', '_coconut.typing.Optional[(_coconut.typing.Tuple[int, _coconut_typevar_A_0, T.Any, T.Any])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #27 (line in Coconut source)



def _rank(tree: _Tree[T.Any]) -> int:  #30 (line in Coconut source)
    return 0 if tree is None else tree[0]  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rank)  #30 (line in Coconut source)


def _tree(x: T.Any, a: _Tree[T.Any], b: _Tree[T.Any]) -> _Tree[T.Any]:  #33 (line in Coconut source)
    return (_rank(b) + 1, x, a, b) if _rank(a) >= _rank(b) else (_rank(a) + 1, x, b, a)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree)  #33 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _merge(a: _Tree[T.Any], b: _Tree[T.Any]) -> _Tree[T.Any]:  #37 (line in Coconut source)
    if a is None or b is None:  #38 (line in Coconut source)
        return b if a is None else a  #39 (line in Coconut source)
    small, big = (b, a) if b[1] < a[1] else (a, b)  #40 (line in Coconut source)
    return _coconut_tail_call_of(_tree)(small[1], small[2], _merge(small[3], big))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #37 (line in Coconut source)


def _from_sorted(xs: T.List[T.Any]) -> _Tree[T.Any]:  #44 (line in Coconut source)
    return reduce(lambda tree, x: (1, x, tree, None), reversed(xs), None)  #44 (line in Coconut source)


# (type checkers take what a data type iterates over from its fields' types)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_sorted)  #44 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_Heap(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
        __match_args__ = ('total', 'tree')  #49 (line in Coconut source)
        def __new__(cls, total: 'T.Any', tree: 'T.Any') -> 'Heap[_coconut.typing.Any]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def total(self) -> 'T.Any':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def tree(self) -> 'T.Any':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_Heap(_coconut.typing.NamedTuple("Heap", [("total", 'T.Any'), ("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
@derive_data_methods  #48 (line in Coconut source)
class Heap(_coconut_data_fields_Heap[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
    """
    data Heap a
    """  #52 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('total', 'tree')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        total: T.Any  #49 (line in Coconut source)
        tree: T.Any  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, tree,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_1]:  #54 (line in Coconut source)
# (in order)
        return iter(unfold(lambda tree: (tree[1], _merge(tree[2], tree[3])) if tree is not None else None, self.tree))  #56 (line in Coconut source)


    def __len__(self) -> int:  #58 (line in Coconut source)
        return self.total  #58 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #60 (line in Coconut source)
        return list(self)[i]  #60 (line in Coconut source)


    def __bool__(self) -> bool:  #62 (line in Coconut source)
        return self.total > 0  #62 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_1]:  #64 (line in Coconut source)
        return list(self)  #64 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #66 (line in Coconut source)
        return x in list(self)  #66 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #68 (line in Coconut source)
        return (isinstance)(other, Heap) and len(self) == len(other) and all((x == y for x, y in zip(self, other)))  #69 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #71 (line in Coconut source)
        return list(self) < list(other)  #71 (line in Coconut source)


    def __hash__(self) -> int:  #73 (line in Coconut source)
        return hash(tuple(self))  #73 (line in Coconut source)


    def __repr__(self) -> str:  #75 (line in Coconut source)
        return f"fromList({list(self)!r})"  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #77 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #77 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, list(self)), (showString("fromList "), 0, False)))  #78 (line in Coconut source)


    @staticmethod  #81 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> Heap[T.Any]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #82 (line in Coconut source)


    def __mempty__(self) -> Heap[_coconut_typevar_A_1]:  #84 (line in Coconut source)
        return empty  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __mappend__(self, other: Heap[_coconut_typevar_A_1]) -> Heap[_coconut_typevar_A_1]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(union)(self, other)  #86 (line in Coconut source)

# (a Heap is Foldable, but not a Functor: see map)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'tree'))  #86 (line in Coconut source)

_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #104 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    class _coconut_data_fields_Entry(_coconut.typing.Tuple['_coconut_typevar_P_0', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_2]):  #92 (line in Coconut source)
        __match_args__ = ('priority', 'payload')  #92 (line in Coconut source)
        def __new__(cls, priority: '_coconut_typevar_P_0', payload: '_coconut_typevar_A_2'):  #92 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def priority(self) -> '_coconut_typevar_P_0':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def payload(self) -> '_coconut_typevar_A_2':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    class _coconut_data_fields_Entry(_coconut.typing.NamedTuple("Entry", [("priority", '_coconut_typevar_P_0'), ("payload", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_2]):  #92 (line in Coconut source)
        __slots__ = ()  #92 (line in Coconut source)
@derive_data_methods  #91 (line in Coconut source)
class Entry(_coconut_data_fields_Entry[_coconut_typevar_P_0, _coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_A_2]):  #92 (line in Coconut source)
    """
    data Entry p a = Entry {priority :: p, payload :: a}
    -- an element for a Heap that's compared by its priority alone
    """  #96 (line in Coconut source)

    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('priority', 'payload')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        priority: _coconut_typevar_P_0  #92 (line in Coconut source)
        payload: _coconut_typevar_A_2  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (priority, payload,) = _coconut.data_field_getters(2)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #98 (line in Coconut source)
        return (isinstance)(other, Entry) and self.priority == other.priority  #98 (line in Coconut source)


    def __hash__(self) -> int:  #100 (line in Coconut source)
        return hash(self.priority)  #100 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #102 (line in Coconut source)
        return self.priority < other.priority  #102 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0]) -> Entry[_coconut_typevar_P_0, _coconut_typevar_B_0]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(Entry)(self.priority, func(self.payload))  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #106 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(Entry, self.priority), func(self.payload))  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('priority', 'payload'))  #106 (line in Coconut source)

priority = ((lambda _coconut_obj: _coconut_obj.priority) if TYPE_CHECKING else _coconut.operator.attrgetter("priority"))  #109 (line in Coconut source)
payload = ((lambda _coconut_obj: _coconut_obj.payload) if TYPE_CHECKING else _coconut.operator.attrgetter("payload"))  #110 (line in Coconut source)

#: empty :: Heap a
empty: Heap[T.Any] = Heap(0, None)  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


def null(heap: Heap[T.Any]) -> bool:  #116 (line in Coconut source)
    """
    null :: Heap a -> Bool
    """  #119 (line in Coconut source)
    return heap.total == 0  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #116 (line in Coconut source)


def size(heap: Heap[T.Any]) -> int:  #123 (line in Coconut source)
    """
    size :: Heap a -> Int
    """  #126 (line in Coconut source)
    return heap.total  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #123 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def singleton(x: _coconut_typevar_A_3) -> Heap[_coconut_typevar_A_3]:  #130 (line in Coconut source)
    """
    singleton :: Ord a => a -> Heap a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(Heap)(1, (1, x, None, None))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #130 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def insert(x: _coconut_typevar_A_4, heap: Heap[_coconut_typevar_A_4]) -> Heap[_coconut_typevar_A_4]:  #137 (line in Coconut source)
    """
    insert :: Ord a => a -> Heap a -> Heap a
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(union)(singleton(x), heap)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #137 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def union(a: Heap[_coconut_typevar_A_5], b: Heap[_coconut_typevar_A_5]) -> Heap[_coconut_typevar_A_5]:  #144 (line in Coconut source)
    """
    union :: Heap a -> Heap a -> Heap a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(Heap)(a.total + b.total, _merge(a.tree, b.tree))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #144 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def minimum(heap: Heap[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #151 (line in Coconut source)
    """
    minimum :: Heap a -> a
    -- an error if the heap is empty
    """  #155 (line in Coconut source)
    if heap.tree is None:  #156 (line in Coconut source)
        return _coconut_tail_call_of(error)("Heap.minimum: empty heap")  #156 (line in Coconut source)
    return heap.tree[1]  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #151 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def deleteMin(heap: Heap[_coconut_typevar_A_7]) -> Heap[_coconut_typevar_A_7]:  #159 (line in Coconut source)
    """
    deleteMin :: Heap a -> Heap a
    """  #162 (line in Coconut source)
    if heap.tree is None:  #163 (line in Coconut source)
        return heap  #163 (line in Coconut source)
    return _coconut_tail_call_of(Heap)(heap.total - 1, _merge(heap.tree[2], heap.tree[3]))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #159 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def adjustMin(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8], heap: Heap[_coconut_typevar_A_8]) -> Heap[_coconut_typevar_A_8]:  #166 (line in Coconut source)
    """
    adjustMin :: (a -> a) -> Heap a -> Heap a
    -- changes the smallest element
    """  #170 (line in Coconut source)
    if heap.tree is None:  #171 (line in Coconut source)
        return heap  #171 (line in Coconut source)
    return _coconut_tail_call_of(insert)(func(heap.tree[1]), deleteMin(heap))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMin)  #166 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def uncons(heap: Heap[_coconut_typevar_A_9]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_9, Heap[_coconut_typevar_A_9]])]:  #174 (line in Coconut source)
    """
    uncons :: Heap a -> Maybe (a, Heap a)
    -- the smallest element, and the rest
    """  #178 (line in Coconut source)
    if heap.tree is None:  #179 (line in Coconut source)
        return nothing  #179 (line in Coconut source)
    return _coconut_tail_call_of(Just)((heap.tree[1], deleteMin(heap)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #174 (line in Coconut source)


viewMin = uncons  #182 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> Heap[_coconut_typevar_A_10]:  #185 (line in Coconut source)
    """
    fromList :: Ord a => [a] -> Heap a
    """  #188 (line in Coconut source)
    _coconut_where_items_0 = sorted(xs)  # type: ignore  #190 (line in Coconut source)


    return _coconut_tail_call_of(Heap)(len(_coconut_where_items_0), _from_sorted(_coconut_where_items_0))  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #185 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #193 (line in Coconut source)

def sort(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> T.List[_coconut_typevar_A_11]:  #193 (line in Coconut source)
    """
    sort :: Ord a => [a] -> [a]
    """  #196 (line in Coconut source)
    return list(fromList(xs))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #193 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #200 (line in Coconut source)

def toUnsortedList(heap: Heap[_coconut_typevar_A_12]) -> T.List[_coconut_typevar_A_12]:  #200 (line in Coconut source)
    """
    toUnsortedList :: Heap a -> [a]
    -- in O(n) (list(heap), which is in order, takes O(n log n))
    """  #204 (line in Coconut source)
    return (list)(unfold(_popped, _pushed(heap.tree, ())))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUnsortedList)  #200 (line in Coconut source)


def _pushed(tree: _Tree[T.Any], stack: T.Any) -> T.Any:  #208 (line in Coconut source)
    return stack if tree is None else (tree, stack)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pushed)  #208 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    def _popped(stack: T.Any) -> T.Any:  #211 (line in Coconut source)
# (the next element of the trees on a stack)
        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #211 (line in Coconut source)
            if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 0:  #211 (line in Coconut source)
                pass  #211 (line in Coconut source)
            elif _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #211 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = stack[0]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 4:  #211 (line in Coconut source)
                    pass  #211 (line in Coconut source)
                else:  #211 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #211 (line in Coconut source)
            else:  #211 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #211 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 0:  #214 (line in Coconut source)
            return None  #214 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2 and _coconut.bool():  #215 (line in Coconut source)
            _coconut_case_item_0 = stack[0]  # pyright: ignore[reportGeneralTypeIssues]  #215 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #215 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 4  #215 (line in Coconut source)
            x = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #215 (line in Coconut source)
            left = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #215 (line in Coconut source)
            right = _coconut_case_item_0[3]  # pyright: ignore[reportGeneralTypeIssues]  #215 (line in Coconut source)
            rest = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #215 (line in Coconut source)
            return (x, _pushed(left, _pushed(right, rest)))  #215 (line in Coconut source)


# Transformations:


        raise _coconut.NotImplementedError  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_match_params('1 stack', {"stack": 'T.Any', "return": 'T.Any'})  #211 (line in Coconut source)
    def _popped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_0:  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #214 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 0):  #214 (line in Coconut source)
                    if not _coconut_match_kwargs:  #214 (line in Coconut source)
                        _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #214 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _popped:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)

                return None  #214 (line in Coconut source)

        if not _coconut_match_check_0:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #215 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #215 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[0]  #215 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #215 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 4):  #215 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[1]  #215 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_2[2]  #215 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_2[3]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_0 = True  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)
                left = _coconut_match_set_name_left  #215 (line in Coconut source)
                right = _coconut_match_set_name_right  #215 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #215 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #215 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _popped:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)

                return (x, _pushed(left, _pushed(right, rest)))  #215 (line in Coconut source)






        if _coconut_match_check_0 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _popped:', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #221 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_B_1], heap: Heap[_coconut_typevar_A_13]) -> Heap[_coconut_typevar_B_1]:  #221 (line in Coconut source)
    """
    map :: Ord b => (a -> b) -> Heap a -> Heap b
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_map(func, toUnsortedList(heap)))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #221 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #228 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def mapMonotonic(func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_2], heap: Heap[_coconut_typevar_A_14]) -> Heap[_coconut_typevar_B_2]:  #228 (line in Coconut source)
    """
    mapMonotonic :: Ord b => (a -> b) -> Heap a -> Heap b
    -- map, for a func that keeps the elements in order
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(Heap)(heap.total, _from_sorted([func(x) for x in heap]))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMonotonic)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def traverse(func: _coconut.typing.Callable[[T.Any], T.Any], heap: Heap[T.Any]) -> T.Any:  #236 (line in Coconut source)
    """
    traverse :: (Applicative t, Ord b) => (a -> t b) -> Heap a -> t (Heap b)
    -- in order
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(fromList, _traverse(func, list(heap)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse)  #236 (line in Coconut source)


mapM = traverse  #244 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #247 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #247 (line in Coconut source)

def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_15], Heap[_coconut_typevar_B_3]], heap: Heap[_coconut_typevar_A_15]) -> Heap[_coconut_typevar_B_3]:  #247 (line in Coconut source)
    """
    concatMap :: (a -> Heap b) -> Heap a -> Heap b
    """  #250 (line in Coconut source)
    return reduce(union, _map(func, toUnsortedList(heap)), empty)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #247 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_16], bool], heap: Heap[_coconut_typevar_A_16]) -> Heap[_coconut_typevar_A_16]:  #254 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Heap a -> Heap a
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_sorted)(_filter(pred, heap))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _sorted(xs: _coconut.typing.Iterable[T.Any]) -> Heap[T.Any]:  #261 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #263 (line in Coconut source)


    return _coconut_tail_call_of(Heap)(len(_coconut_where_items_1), _from_sorted(_coconut_where_items_1))  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  #261 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #266 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_17], bool], heap: Heap[_coconut_typevar_A_17]) -> (_coconut.typing.Tuple[Heap[_coconut_typevar_A_17], Heap[_coconut_typevar_A_17]]):  #266 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Heap a -> (Heap a, Heap a)
    """  #269 (line in Coconut source)
    return (filter(pred, heap), filter(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), heap))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #266 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #273 (line in Coconut source)

def split(x: _coconut_typevar_A_18, heap: Heap[_coconut_typevar_A_18]) -> (_coconut.typing.Tuple[Heap[_coconut_typevar_A_18], Heap[_coconut_typevar_A_18], Heap[_coconut_typevar_A_18]]):  #273 (line in Coconut source)
    """
    split :: a -> Heap a -> (Heap a, Heap a, Heap a)
    -- the elements smaller than x, equal to it, and larger than it
    """  #277 (line in Coconut source)
    return (_sorted((y for y in heap if y < x)), _sorted((y for y in heap if y == x)), _sorted((y for y in heap if y > x)))  # type: ignore  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #273 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #281 (line in Coconut source)

def take(n: int, heap: Heap[_coconut_typevar_A_19]) -> Heap[_coconut_typevar_A_19]:  #281 (line in Coconut source)
    """
    take :: Int -> Heap a -> Heap a
    -- the n smallest elements
    """  #285 (line in Coconut source)
    return splitAt(n, heap)[0]  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #281 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #289 (line in Coconut source)

def drop(n: int, heap: Heap[_coconut_typevar_A_20]) -> Heap[_coconut_typevar_A_20]:  #289 (line in Coconut source)
    """
    drop :: Int -> Heap a -> Heap a
    """  #292 (line in Coconut source)
    return splitAt(n, heap)[1]  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #289 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #296 (line in Coconut source)

def splitAt(n: int, heap: Heap[_coconut_typevar_A_21]) -> (_coconut.typing.Tuple[Heap[_coconut_typevar_A_21], Heap[_coconut_typevar_A_21]]):  #296 (line in Coconut source)
    """
    splitAt :: Int -> Heap a -> (Heap a, Heap a)
    """  #299 (line in Coconut source)
    _coconut_where_xs_0 = list(heap)  #301 (line in Coconut source)


    return (_sorted(_coconut_where_xs_0[:max(n, 0)]), _sorted(_coconut_where_xs_0[max(n, 0):]))  #300 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #296 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #304 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_22], bool], heap: Heap[_coconut_typevar_A_22]) -> Heap[_coconut_typevar_A_22]:  #304 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> Heap a -> Heap a
    """  #307 (line in Coconut source)
    return span(pred, heap)[0]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #304 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #311 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_23], bool], heap: Heap[_coconut_typevar_A_23]) -> Heap[_coconut_typevar_A_23]:  #311 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> Heap a -> Heap a
    """  #314 (line in Coconut source)
    return span(pred, heap)[1]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #311 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_24], bool], heap: Heap[_coconut_typevar_A_24]) -> (_coconut.typing.Tuple[Heap[_coconut_typevar_A_24], Heap[_coconut_typevar_A_24]]):  #318 (line in Coconut source)
    """
    span :: (a -> Bool) -> Heap a -> (Heap a, Heap a)
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(list(takewhile(pred, heap))), heap)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #318 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_25], bool], heap: Heap[_coconut_typevar_A_25]) -> (_coconut.typing.Tuple[Heap[_coconut_typevar_A_25], Heap[_coconut_typevar_A_25]]):  #325 (line in Coconut source)
    """
    break :: (a -> Bool) -> Heap a -> (Heap a, Heap a)
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), heap)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #325 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def group(heap: Heap[_coconut_typevar_A_26]) -> Heap[Heap[_coconut_typevar_A_26]]:  #332 (line in Coconut source)
    """
    group :: Heap a -> Heap (Heap a)
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), heap)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #332 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def groupBy(same: _coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], bool], heap: Heap[_coconut_typevar_A_27]) -> Heap[Heap[_coconut_typevar_A_27]]:  #339 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> Heap a -> Heap (Heap a)
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(_sorted)((_sorted(xs) for xs in _List.groupBy(same, list(heap))))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #339 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def nub(heap: Heap[_coconut_typevar_A_28]) -> Heap[_coconut_typevar_A_28]:  #346 (line in Coconut source)
    """
    nub :: Heap a -> Heap a
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(_sorted)((minimum(same) for same in group(heap)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #346 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def intersect(a: Heap[_coconut_typevar_A_29], b: Heap[_coconut_typevar_A_29]) -> Heap[_coconut_typevar_A_29]:  #353 (line in Coconut source)
    """
    intersect :: Heap a -> Heap a -> Heap a
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(intersectWith)(lambda x, _: x, a, b)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #353 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def intersectWith(func: _coconut.typing.Callable[[_coconut_typevar_A_30, _coconut_typevar_A_30], _coconut_typevar_B_4], a: Heap[_coconut_typevar_A_30], b: Heap[_coconut_typevar_A_30]) -> Heap[_coconut_typevar_B_4]:  #360 (line in Coconut source)
    """
    intersectWith :: Ord b => (a -> a -> b) -> Heap a -> Heap a -> Heap b
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(unfold(_coconut_partial(_next_match, func), (a, b)))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectWith)  #360 (line in Coconut source)


if TYPE_CHECKING:  #367 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    def _next_match(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], heaps: (_coconut.typing.Tuple[Heap[T.Any], Heap[T.Any]])) -> T.Any:  #367 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #367 (line in Coconut source)
            if _coconut.isinstance(heaps, _coconut.tuple) and _coconut.len(heaps) == 2:  #367 (line in Coconut source)
                pass  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(heaps, heaps if not _coconut.isinstance(heaps, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #367 (line in Coconut source)
        _coconut_case_item_1 = heaps  #370 (line in Coconut source)
        if _coconut.bool():  #370 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #370 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #370 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #370 (line in Coconut source)
            _coconut_case_ys_0 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #370 (line in Coconut source)
            if not _coconut_case_xs_0 or not _coconut_case_ys_0:  #370 (line in Coconut source)
                return None  #370 (line in Coconut source)
        _coconut_case_item_2 = heaps  #371 (line in Coconut source)
        if _coconut.bool():  #371 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_case_ys_1 = _coconut_sentinel  #371 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #371 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #371 (line in Coconut source)
            if minimum(_coconut_case_xs_1) < minimum(_coconut_case_ys_1):  #371 (line in Coconut source)
                return _next_match(func, (deleteMin(_coconut_case_xs_1), _coconut_case_ys_1))  #371 (line in Coconut source)
        _coconut_case_item_3 = heaps  #372 (line in Coconut source)
        if _coconut.bool():  #372 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_case_ys_2 = _coconut_sentinel  #372 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #372 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #372 (line in Coconut source)
            if minimum(_coconut_case_ys_2) < minimum(_coconut_case_xs_2):  #372 (line in Coconut source)
                return _next_match(func, (_coconut_case_xs_2, deleteMin(_coconut_case_ys_2)))  #372 (line in Coconut source)
        if _coconut.isinstance(heaps, _coconut.abc.Sequence) and _coconut.len(heaps) == 2:  #373 (line in Coconut source)
            _coconut_case_xs_3 = _coconut_case_ys_3 = _coconut_sentinel  #373 (line in Coconut source)
            return (func(minimum(_coconut_case_xs_3), minimum(_coconut_case_ys_3)), (deleteMin(_coconut_case_xs_3), deleteMin(_coconut_case_ys_3)))  #373 (line in Coconut source)


        raise _coconut.NotImplementedError  #367 (line in Coconut source)
else:  #367 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    @_coconut_match_params('2 func, heaps', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "heaps": '(_coconut.typing.Tuple[Heap[T.Any], Heap[T.Any]])', "return": 'T.Any'})  # (what's in both heaps next, with the rest of them)  #368 (line in Coconut source)
    def _next_match(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #367 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #367 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #367 (line in Coconut source)
        while True:  #367 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #367 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #367 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #367 (line in Coconut source)
            if not _coconut_match_check_1:  #370 (line in Coconut source)
                if _coconut_match_args_len == 2:  #370 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #370 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #370 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_3[0]  #370 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_3[1]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_1 = True  #370 (line in Coconut source)
                if _coconut_match_check_1:  #370 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #370 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #370 (line in Coconut source)
                    if not xs or not ys:  #370 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #370 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_match:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #370 (line in Coconut source)

                        return None  #370 (line in Coconut source)
                    else:  #370 (line in Coconut source)
                        _coconut_match_check_1 = False  #370 (line in Coconut source)

            if not _coconut_match_check_1:  #371 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #371 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #371 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #371 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #371 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_4[0]  #371 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_4[1]  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_1 = True  #371 (line in Coconut source)
                if _coconut_match_check_1:  #371 (line in Coconut source)
                    func = _coconut_match_set_name_func  #371 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #371 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #371 (line in Coconut source)
                    if minimum(xs) < minimum(ys):  #371 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #371 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_match:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #371 (line in Coconut source)

                        try:  #371 (line in Coconut source)
                            _coconut_tre_check_0 = _next_match is _coconut_recursive_func_0  #371 (line in Coconut source)
                        except _coconut.NameError:  #371 (line in Coconut source)
                            _coconut_tre_check_0 = False  #371 (line in Coconut source)
                        if _coconut_tre_check_0:  #371 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, (deleteMin(xs), ys))  #371 (line in Coconut source)
                            continue  #371 (line in Coconut source)
                        else:  #371 (line in Coconut source)
                            return _coconut_tail_call_of(_next_match)(func, (deleteMin(xs), ys))  #371 (line in Coconut source)

                    else:  #371 (line in Coconut source)
                        _coconut_match_check_1 = False  #371 (line in Coconut source)

            if not _coconut_match_check_1:  #372 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #372 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #372 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #372 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_5[0]  #372 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_5[1]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_1 = True  #372 (line in Coconut source)
                if _coconut_match_check_1:  #372 (line in Coconut source)
                    func = _coconut_match_set_name_func  #372 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #372 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #372 (line in Coconut source)
                    if minimum(ys) < minimum(xs):  #372 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #372 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_match:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #372 (line in Coconut source)

                        try:  #372 (line in Coconut source)
                            _coconut_tre_check_0 = _next_match is _coconut_recursive_func_0  #372 (line in Coconut source)
                        except _coconut.NameError:  #372 (line in Coconut source)
                            _coconut_tre_check_0 = False  #372 (line in Coconut source)
                        if _coconut_tre_check_0:  #372 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, (xs, deleteMin(ys)))  #372 (line in Coconut source)
                            continue  #372 (line in Coconut source)
                        else:  #372 (line in Coconut source)
                            return _coconut_tail_call_of(_next_match)(func, (xs, deleteMin(ys)))  #372 (line in Coconut source)

                    else:  #372 (line in Coconut source)
                        _coconut_match_check_1 = False  #372 (line in Coconut source)

            if not _coconut_match_check_1:  #373 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #373 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #373 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #373 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #373 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_6[0]  #373 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_6[1]  #373 (line in Coconut source)
                        if not _coconut_match_kwargs:  #373 (line in Coconut source)
                            _coconut_match_check_1 = True  #373 (line in Coconut source)
                if _coconut_match_check_1:  #373 (line in Coconut source)
                    func = _coconut_match_set_name_func  #373 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #373 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #373 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #373 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_match:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)

                    return (func(minimum(xs), minimum(ys)), (deleteMin(xs), deleteMin(ys)))  #373 (line in Coconut source)



            if _coconut_match_check_1 is False:  #367 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _next_match:', _coconut_match_args, _coconut_match_kwargs)  #367 (line in Coconut source)
            return None  #367 (line in Coconut source)

    _coconut_recursive_func_0 = _next_match  #367 (line in Coconut source)



_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def replicate(x: _coconut_typevar_A_31, n: int) -> Heap[_coconut_typevar_A_31]:  #376 (line in Coconut source)
    """
    replicate :: Ord a => a -> Int -> Heap a
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(_sorted)([x,] * n)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #376 (line in Coconut source)


__all__ = [  #383 (line in Coconut source)
    "deleteMin",  #384 (line in Coconut source)
    "Heap",  #385 (line in Coconut source)
    "Entry",  #386 (line in Coconut source)
    "priority",  #387 (line in Coconut source)
    "payload",  #388 (line in Coconut source)
    "empty",  #389 (line in Coconut source)
    "null",  #390 (line in Coconut source)
    "size",  #391 (line in Coconut source)
    "singleton",  #392 (line in Coconut source)
    "insert",  #393 (line in Coconut source)
    "union",  #394 (line in Coconut source)
    "minimum",  #395 (line in Coconut source)
    "adjustMin",  #396 (line in Coconut source)
    "uncons",  #397 (line in Coconut source)
    "viewMin",  #398 (line in Coconut source)
    "fromList",  #399 (line in Coconut source)
    "sort",  #400 (line in Coconut source)
    "toUnsortedList",  #401 (line in Coconut source)
    "map",  #402 (line in Coconut source)
    "mapMonotonic",  #403 (line in Coconut source)
    "traverse",  #404 (line in Coconut source)
    "mapM",  #405 (line in Coconut source)
    "concatMap",  #406 (line in Coconut source)
    "filter",  #407 (line in Coconut source)
    "partition",  #408 (line in Coconut source)
    "split",  #409 (line in Coconut source)
    "take",  #410 (line in Coconut source)
    "drop",  #411 (line in Coconut source)
    "splitAt",  #412 (line in Coconut source)
    "takeWhile",  #413 (line in Coconut source)
    "dropWhile",  #414 (line in Coconut source)
    "span",  #415 (line in Coconut source)
    "break_",  #416 (line in Coconut source)
    "group",  #417 (line in Coconut source)
    "groupBy",  #418 (line in Coconut source)
    "nub",  #419 (line in Coconut source)
    "intersect",  #420 (line in Coconut source)
    "intersectWith",  #421 (line in Coconut source)
    "replicate"]  #422 (line in Coconut source)
