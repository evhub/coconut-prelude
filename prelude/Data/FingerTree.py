#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d002c32

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/FingerTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.FingerTree (the fingertree package): sequences that are quick to change
at both ends, to join, and to split by a measure of their elements.

The type of the elements says what an element's measure is, and the measures
are combined with their Monoid. What the measure is decides what the tree is:

    data Word_(text: str):
        def __measure__(self) = (Sum(1), Sum(len(self.text)))

    words = fromList(map(Word_, ["finger", "trees", "are", "fun"]))
    measure(words) == (Sum(4), Sum(17))
    before, after = split((def ((count, length)) => length.getSum > 12), words)
    # before has "finger" and "trees", which are 11 letters long

With a count, it's a list with random access; with a maximum, a priority queue
(see Data.PriorityQueue.FingerTree); and with the largest key, an ordered
sequence (see Data.IntervalMap.FingerTree).

viewl, viewr, cons, and snoc take constant time (amortized), and append,
split, and search logarithmic time. (<|) and (|>) are cons and snoc, since
Coconut has pipes with those names.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import asTypeOf  #27 (line in Coconut source)
from prelude.base.classes import mappend  #27 (line in Coconut source)
from prelude.base.classes import mempty  #27 (line in Coconut source)
from prelude.base.foldable import foldr  #28 (line in Coconut source)
from prelude.base.foldable import toList  #28 (line in Coconut source)
from prelude.base.foldable import traverse  #28 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import noInstance  #29 (line in Coconut source)
from prelude.base.show import showParen  #30 (line in Coconut source)
from prelude.base.show import showsPrec  #30 (line in Coconut source)
from prelude.base.show import showString  #30 (line in Coconut source)
from prelude.base.types import error  #31 (line in Coconut source)


# Elements:


@_coconut_tco  #37 (line in Coconut source)
def measure(x: T.Any) -> T.Any:  #37 (line in Coconut source)
    """
    class Monoid v => Measured v a | a -> v where measure :: a -> v
    -- the __measure__ method of an element's type, and the measures of all of
    --  the elements of a FingerTree together, in constant time
    """  #42 (line in Coconut source)
    if (defines)(x, "__measure__"):  #45 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__measure__"))()  #44 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Measured", x)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measure)  #37 (line in Coconut source)


class _Node(_coconut.NamedTuple("_Node", [("total", 'T.Any'), ("items", 'T.Tuple[T.Any, ...]')])):  #50 (line in Coconut source)
    """Two or three elements, or nodes, which are the elements of the middle of a tree."""  #51 (line in Coconut source)

    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('total', 'items')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        total: T.Any  #50 (line in Coconut source)
        items: T.Tuple[T.Any, ...]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, items,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    def __measure__(self) -> T.Any:  #53 (line in Coconut source)
        return self.total  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'items'))  #53 (line in Coconut source)

if TYPE_CHECKING:  # one to four elements, at either end of a tree  #56 (line in Coconut source)
    _Digit = _coconut.TypeAliasType("_Digit", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  # one to four elements, at either end of a tree  #56 (line in Coconut source)
else:  # one to four elements, at either end of a tree  #56 (line in Coconut source)
    _Digit = _coconut_type_alias('_Digit', 'T.Tuple[T.Any, ...]', _coconut.globals())  # one to four elements, at either end of a tree  #56 (line in Coconut source)



class _coconut_union__Tree(_coconut.union_base):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Empty], _coconut.typing.Type[_Single], _coconut.typing.Type[_Deep]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Tree]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('_Empty', '_Single', '_Deep')  #59 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Tree = _coconut.class_named(_coconut_py_str('_Tree'))(_coconut_union__Tree)  #59 (line in Coconut source)
class _Empty(_coconut_union__Tree, _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class _Single(_coconut_union__Tree, _coconut.NamedTuple("_Single", [("x", 'T.Any')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('x',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        x: T.Any  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #61 (line in Coconut source)
class _Deep(_coconut_union__Tree, _coconut.NamedTuple("_Deep", [("total", 'T.Any'), ("front", '_Digit'), ("middle", '_Tree'), ("back", '_Digit')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('total', 'front', 'middle', 'back')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        total: T.Any  #62 (line in Coconut source)
        front: _Digit  #62 (line in Coconut source)
        middle: _Tree  #62 (line in Coconut source)
        back: _Digit  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, front, middle, back,) = _coconut.data_field_getters(4)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'front', 'middle', 'back'))  #62 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    _Tree: _coconut.typing.TypeAlias = _Empty | _Single | _Deep  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union__Tree.__union_variants__ = (_Empty, _Single, _Deep)  #59 (line in Coconut source)
    _coconut_union__Tree.__union__ = _coconut_union__Tree  #59 (line in Coconut source)
    _Tree = _coconut_union__Tree  #59 (line in Coconut source)

_empty = _Empty()  #65 (line in Coconut source)


def _total(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #68 (line in Coconut source)
    return reduce(mappend, map(measure, xs))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_total)  #68 (line in Coconut source)


def _node(*items: T.Any) -> _Node:  #71 (line in Coconut source)
    return _Node(_total(items), items)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #71 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _measure_tree(tree: _Tree) -> T.Any:  #74 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #74 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #74 (line in Coconut source)
                pass  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #74 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #76 (line in Coconut source)
            return mempty  #76 (line in Coconut source)
        if _coconut.isinstance(tree, _Single):  #77 (line in Coconut source)
            x = tree.x  #77 (line in Coconut source)
            return measure(x)  #77 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep):  #78 (line in Coconut source)
            total = tree.total  #78 (line in Coconut source)
            return total  #78 (line in Coconut source)


        raise _coconut.NotImplementedError  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": 'T.Any'})  #74 (line in Coconut source)
    def _measure_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Empty):  #76 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Empty and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _Empty, '_Empty', 0)  #76 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)

                return mempty  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Single):  #77 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Single and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Single, '_Single', 1)  #77 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)

                return _coconut_tail_call_of(measure)(x)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Deep):  #78 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Deep and _coconut.len(_coconut_match_temp_4) == 4 else _coconut_match_data_fields(_coconut_match_temp_4, _Deep, '_Deep', 4)  #78 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_5[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                total = _coconut_match_set_name_total  #78 (line in Coconut source)

                return total  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _measure_tree', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




def _deep(front: _Digit, middle: _Tree, back: _Digit) -> _Tree:  #81 (line in Coconut source)
    return _Deep(  #82 (line in Coconut source)
        (mappend)((mappend)(_total(front), _measure_tree(middle)), _total(back)),  #83 (line in Coconut source)
        front,  #84 (line in Coconut source)
        middle,  #85 (line in Coconut source)
        back)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deep)  #81 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _build(xs: T.Tuple[T.Any, ...]) -> _Tree:  #90 (line in Coconut source)
        """The tree of any number of elements, a layer at a time."""  #90 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #93 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 0:  #93 (line in Coconut source)
            return _empty  #93 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #94 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 1:  #94 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
            return _Single(x)  #94 (line in Coconut source)
        if len(xs) <= 8:  #95 (line in Coconut source)
            return _deep(xs[:len(xs) // 2], _empty, xs[len(xs) // 2:])  #95 (line in Coconut source)
        _coconut_where_front_0 = 2 + (len(xs) - 2) % 3  #99 (line in Coconut source)


        return _deep(  #96 (line in Coconut source)
            xs[:_coconut_where_front_0], _build(tuple(starmap(_node, groupsof(3, xs[_coconut_where_front_0:-3])))), xs[-3:])  #97 (line in Coconut source)

else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Tuple[T.Any, ...]', "return": '_Tree'})  #90 (line in Coconut source)
    def _build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """The tree of any number of elements, a layer at a time."""  #90 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #90 (line in Coconut source)
        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if not TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #93 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_1 = True  #93 (line in Coconut source)
                if _coconut_match_check_1:  #93 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #93 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #93 (line in Coconut source)

                    return _empty  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 1):  #94 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #94 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)

                    return _Single(x)  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #95 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #95 (line in Coconut source)
                if len(xs) <= 8:  #95 (line in Coconut source)

                    return _coconut_tail_call_of(_deep)(xs[:len(xs) // 2], _empty, xs[len(xs) // 2:])  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_1 = False  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #96 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_9  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #96 (line in Coconut source)

                _coconut_where_front_0 = 2 + (len(xs) - 2) % 3  #99 (line in Coconut source)


                return _coconut_tail_call_of(_deep)(xs[:_coconut_where_front_0]  #96 (line in Coconut source)
                    , _build(tuple(starmap(_node, groupsof(3, xs[_coconut_where_front_0:-3])))), xs[-3:])  #97 (line in Coconut source)


        if _coconut_match_check_1 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




if TYPE_CHECKING:  #102 (line in Coconut source)
    def _items(tree: _Tree) -> _coconut.typing.Iterable[T.Any]:  #102 (line in Coconut source)
        """The elements of a tree."""  #102 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #102 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #102 (line in Coconut source)
                pass  #102 (line in Coconut source)
            else:  #102 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #102 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #105 (line in Coconut source)
            return ()  #105 (line in Coconut source)
        if _coconut.isinstance(tree, _Single):  #106 (line in Coconut source)
            x = tree.x  #106 (line in Coconut source)
            return (x,)  #106 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep):  #107 (line in Coconut source)
            front = tree.front  #107 (line in Coconut source)
            middle = tree.middle  #107 (line in Coconut source)
            back = tree.back  #107 (line in Coconut source)
            return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: front), lambda: flatten(map(((lambda _coconut_obj: _coconut_obj.items) if TYPE_CHECKING else _coconut.operator.attrgetter("items")), _items(middle))), _coconut_eager_thunk(lambda: back)))))  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": '_coconut.typing.Iterable[T.Any]'})  #102 (line in Coconut source)
    def _items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """The elements of a tree."""  #102 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        if not _coconut_match_check_2:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Empty):  #105 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Empty and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, _Empty, '_Empty', 0)  #105 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_2 = True  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)

                return ()  #105 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Single):  #106 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Single and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _Single, '_Single', 1)  #106 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)

                return (x,)  #106 (line in Coconut source)

        if not _coconut_match_check_2:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _Deep):  #107 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Deep and _coconut.len(_coconut_match_temp_14) == 4 else _coconut_match_data_fields(_coconut_match_temp_14, _Deep, '_Deep', 4)  #107 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_15[1]  #107 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_15[2]  #107 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_15[3]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_2 = True  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                front = _coconut_match_set_name_front  #107 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #107 (line in Coconut source)
                back = _coconut_match_set_name_back  #107 (line in Coconut source)

                return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: front), lambda: flatten(map(((lambda _coconut_obj: _coconut_obj.items) if TYPE_CHECKING else _coconut.operator.attrgetter("items")), _items(middle))), _coconut_eager_thunk(lambda: back)))))  #108 (line in Coconut source)



        if _coconut_match_check_2 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _items', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)




if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _cons(x: T.Any, tree: _Tree) -> _Tree:  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #112 (line in Coconut source)
                pass  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #112 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #114 (line in Coconut source)
            return _Single(x)  #114 (line in Coconut source)
        if _coconut.isinstance(tree, _Single):  #115 (line in Coconut source)
            y = tree.x  #115 (line in Coconut source)
            return _deep((x,), _empty, (y,))  #115 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep) and _coconut.isinstance(tree.front, _coconut.abc.Sequence) and not _coconut.isinstance(tree.front, (_coconut.str, _coconut.bytes)) and _coconut.len(tree.front) == 4 and _coconut.bool():  #116 (line in Coconut source)
            _coconut_case_total_0 = tree.total  #116 (line in Coconut source)
            a = tree.front[0]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            b = tree.front[1]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            c = tree.front[2]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            d = tree.front[3]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            _coconut_case_middle_0 = tree.middle  #116 (line in Coconut source)
            _coconut_case_back_0 = tree.back  #116 (line in Coconut source)
            return _Deep((mappend)(measure(x), _coconut_case_total_0), (x, a), _cons(_node(b, c, d), _coconut_case_middle_0), _coconut_case_back_0)  #117 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep):  #118 (line in Coconut source)
            front = _coconut_sentinel  #118 (line in Coconut source)
            _coconut_case_total_1 = tree.total  #118 (line in Coconut source)
            _coconut_case_middle_1 = tree.middle  #118 (line in Coconut source)
            _coconut_case_back_1 = tree.back  #118 (line in Coconut source)
            return _Deep(  #118 (line in Coconut source)
                (mappend)  #119 (line in Coconut source)
                (  #118 (line in Coconut source)
                measure(x), _coconut_case_total_1), (x, *front), _coconut_case_middle_1, _coconut_case_back_1)  #119 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('2 x, tree', {"x": 'T.Any', "tree": '_Tree', "return": '_Tree'})  #112 (line in Coconut source)
    def _cons(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_3:  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Empty):  #114 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Empty and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, _Empty, '_Empty', 0)  #114 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_3 = True  #114 (line in Coconut source)
            if _coconut_match_check_3:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return _Single(x)  #114 (line in Coconut source)

        if not _coconut_match_check_3:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Single):  #115 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Single and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, _Single, '_Single', 1)  #115 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_19[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_3 = True  #115 (line in Coconut source)
            if _coconut_match_check_3:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                y = _coconut_match_set_name_y  #115 (line in Coconut source)

                return _coconut_tail_call_of(_deep)((x,), _empty, (y,))  #115 (line in Coconut source)

        if not _coconut_match_check_3:  #116 (line in Coconut source)
            if not TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], _Deep)) if _coconut_match_args_len == 2 else False  #116 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #116 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, _Deep)):  #116 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Deep and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, _Deep, '_Deep', 4)  #116 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_total = _coconut_match_temp_21[0]  #116 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[1]  #116 (line in Coconut source)
                            _coconut_match_set_name_middle = _coconut_match_temp_21[2]  #116 (line in Coconut source)
                            _coconut_match_set_name_back = _coconut_match_temp_21[3]  #116 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 4):  #116 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_22[0]  #116 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_22[1]  #116 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_22[2]  #116 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_22[3]  #116 (line in Coconut source)
                                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                    _coconut_match_check_3 = True  #116 (line in Coconut source)
                if _coconut_match_check_3:  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)
                    total = _coconut_match_set_name_total  #116 (line in Coconut source)
                    a = _coconut_match_set_name_a  #116 (line in Coconut source)
                    b = _coconut_match_set_name_b  #116 (line in Coconut source)
                    c = _coconut_match_set_name_c  #116 (line in Coconut source)
                    d = _coconut_match_set_name_d  #116 (line in Coconut source)
                    middle = _coconut_match_set_name_middle  #116 (line in Coconut source)
                    back = _coconut_match_set_name_back  #116 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, _Deep(total, (a, b, c, d), middle, back))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    return _Deep((mappend)(measure(x), total), (x, a), _cons(_node(b, c, d), middle), back)  #117 (line in Coconut source)

        if not _coconut_match_check_3:  #118 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #118 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #118 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #118 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, _Deep)):  #118 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Deep and _coconut.len(_coconut_match_temp_23) == 4 else _coconut_match_data_fields(_coconut_match_temp_23, _Deep, '_Deep', 4)  #118 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_total = _coconut_match_temp_24[0]  #118 (line in Coconut source)
                            _coconut_match_set_name_front = _coconut_match_temp_24[1]  #118 (line in Coconut source)
                            _coconut_match_set_name_middle = _coconut_match_temp_24[2]  #118 (line in Coconut source)
                            _coconut_match_set_name_back = _coconut_match_temp_24[3]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_3 = True  #118 (line in Coconut source)
                if _coconut_match_check_3:  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)
                    total = _coconut_match_set_name_total  #118 (line in Coconut source)
                    front = _coconut_match_set_name_front  #118 (line in Coconut source)
                    middle = _coconut_match_set_name_middle  #118 (line in Coconut source)
                    back = _coconut_match_set_name_back  #118 (line in Coconut source)

                    return _Deep(  #118 (line in Coconut source)
                        (mappend)  #119 (line in Coconut source)
                        (  #118 (line in Coconut source)
                        measure(x), total), (x, *front), middle, back)  #119 (line in Coconut source)



        if _coconut_match_check_3 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cons', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _snoc(tree: _Tree, x: T.Any) -> _Tree:  #123 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #123 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #123 (line in Coconut source)
                pass  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #123 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #125 (line in Coconut source)
            return _Single(x)  #125 (line in Coconut source)
        if _coconut.isinstance(tree, _Single):  #126 (line in Coconut source)
            y = tree.x  #126 (line in Coconut source)
            return _deep((y,), _empty, (x,))  #126 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep) and _coconut.isinstance(tree.back, _coconut.abc.Sequence) and not _coconut.isinstance(tree.back, (_coconut.str, _coconut.bytes)) and _coconut.len(tree.back) == 4 and _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_total_2 = tree.total  #127 (line in Coconut source)
            _coconut_case_front_0 = tree.front  #127 (line in Coconut source)
            _coconut_case_middle_2 = tree.middle  #127 (line in Coconut source)
            a = tree.back[0]  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
            b = tree.back[1]  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
            c = tree.back[2]  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
            d = tree.back[3]  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
            return _Deep((mappend)(_coconut_case_total_2, measure(x)), _coconut_case_front_0, _snoc(_coconut_case_middle_2, _node(a, b, c)), (d, x))  #128 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep):  #129 (line in Coconut source)
            back = _coconut_sentinel  #129 (line in Coconut source)
            _coconut_case_total_3 = tree.total  #129 (line in Coconut source)
            _coconut_case_front_1 = tree.front  #129 (line in Coconut source)
            _coconut_case_middle_3 = tree.middle  #129 (line in Coconut source)
            return _Deep(  #129 (line in Coconut source)
                (mappend)(_coconut_case_total_3, measure(x)), _coconut_case_front_1, _coconut_case_middle_3, (*back, x))  #130 (line in Coconut source)


        raise _coconut.NotImplementedError  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 tree, x', {"tree": '_Tree', "x": 'T.Any', "return": '_Tree'})  #123 (line in Coconut source)
    def _snoc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
        if not _coconut_match_check_4:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Empty):  #125 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Empty and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, _Empty, '_Empty', 0)  #125 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #125 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_4 = True  #125 (line in Coconut source)
            if _coconut_match_check_4:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)

                return _Single(x)  #125 (line in Coconut source)

        if not _coconut_match_check_4:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Single):  #126 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Single and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, _Single, '_Single', 1)  #126 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #126 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_30[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_4 = True  #126 (line in Coconut source)
            if _coconut_match_check_4:  #126 (line in Coconut source)
                y = _coconut_match_set_name_y  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)

                return _coconut_tail_call_of(_deep)((y,), _empty, (x,))  #126 (line in Coconut source)

        if not _coconut_match_check_4:  #127 (line in Coconut source)
            if not TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], _Deep)) if 1 <= _coconut_match_args_len <= 2 else False  #127 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #127 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, _Deep)):  #127 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is _Deep and _coconut.len(_coconut_match_temp_31) == 4 else _coconut_match_data_fields(_coconut_match_temp_31, _Deep, '_Deep', 4)  #127 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #127 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #127 (line in Coconut source)
                            _coconut_match_set_name_total = _coconut_match_temp_33[0]  #127 (line in Coconut source)
                            _coconut_match_set_name_front = _coconut_match_temp_33[1]  #127 (line in Coconut source)
                            _coconut_match_set_name_middle = _coconut_match_temp_33[2]  #127 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33[3]  #127 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 4):  #127 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_34[0]  #127 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_34[1]  #127 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_34[2]  #127 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_34[3]  #127 (line in Coconut source)
                                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                    _coconut_match_check_4 = True  #127 (line in Coconut source)
                if _coconut_match_check_4:  #127 (line in Coconut source)
                    total = _coconut_match_set_name_total  #127 (line in Coconut source)
                    front = _coconut_match_set_name_front  #127 (line in Coconut source)
                    middle = _coconut_match_set_name_middle  #127 (line in Coconut source)
                    a = _coconut_match_set_name_a  #127 (line in Coconut source)
                    b = _coconut_match_set_name_b  #127 (line in Coconut source)
                    c = _coconut_match_set_name_c  #127 (line in Coconut source)
                    d = _coconut_match_set_name_d  #127 (line in Coconut source)
                    x = _coconut_match_set_name_x  #127 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #127 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Deep(total, front, middle, (a, b, c, d)), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #127 (line in Coconut source)

                    return _Deep((mappend)(total, measure(x)), front, _snoc(middle, _node(a, b, c)), (d, x))  #128 (line in Coconut source)

        if not _coconut_match_check_4:  #129 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, _Deep)):  #129 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is _Deep and _coconut.len(_coconut_match_temp_35) == 4 else _coconut_match_data_fields(_coconut_match_temp_35, _Deep, '_Deep', 4)  #129 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36  #129 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #129 (line in Coconut source)
                            _coconut_match_set_name_total = _coconut_match_temp_37[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_front = _coconut_match_temp_37[1]  #129 (line in Coconut source)
                            _coconut_match_set_name_middle = _coconut_match_temp_37[2]  #129 (line in Coconut source)
                            _coconut_match_set_name_back = _coconut_match_temp_37[3]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_4 = True  #129 (line in Coconut source)
                if _coconut_match_check_4:  #129 (line in Coconut source)
                    total = _coconut_match_set_name_total  #129 (line in Coconut source)
                    front = _coconut_match_set_name_front  #129 (line in Coconut source)
                    middle = _coconut_match_set_name_middle  #129 (line in Coconut source)
                    back = _coconut_match_set_name_back  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)

                    return _Deep(  #129 (line in Coconut source)
                        (mappend)  #130 (line in Coconut source)
                        (  #129 (line in Coconut source)
                        total, measure(x)), front, middle, (*back, x))  #130 (line in Coconut source)



        if _coconut_match_check_4 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _snoc', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def _deep_front(front: _Digit, middle: _Tree, back: _Digit) -> _Tree:  #134 (line in Coconut source)
        """_deep, for a front that might have nothing in it."""  #134 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((front,)))  #137 (line in Coconut source)
        _coconut_case_item_0 = front  #137 (line in Coconut source)
        if _coconut.isinstance(middle, _Empty) and _coconut.bool():  #137 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #137 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #137 (line in Coconut source)
            return _build(back)  #137 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((front,)))  #138 (line in Coconut source)
        if _coconut.isinstance(front, _coconut.abc.Sequence) and not _coconut.isinstance(front, (_coconut.str, _coconut.bytes)) and _coconut.len(front) == 0:  #138 (line in Coconut source)
            _coconut_case_middle_4 = _coconut_sentinel  #138 (line in Coconut source)
            _coconut_where_node_0, _coconut_where_rest_0 = _uncons(_coconut_case_middle_4)  #139 (line in Coconut source)
            return _deep(_coconut_where_node_0.items, _coconut_where_rest_0, back)  #138 (line in Coconut source)

        return _deep(front, middle, back)  #140 (line in Coconut source)


else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('0 front, middle, back', {"front": '_Digit', "middle": '_Tree', "back": '_Digit', "return": '_Tree'})  #134 (line in Coconut source)
    def _deep_front(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """_deep, for a front that might have nothing in it."""  #134 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_5:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("back" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #137 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("back")  #137 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 0) and (_coconut.isinstance(_coconut_match_temp_39, _Empty)):  #137 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Empty and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, _Empty, '_Empty', 0)  #137 (line in Coconut source)
                    _coconut_match_set_name_back = _coconut_match_temp_40  #137 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_5 = True  #137 (line in Coconut source)
            if _coconut_match_check_5:  #137 (line in Coconut source)
                back = _coconut_match_set_name_back  #137 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #137 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), _Empty(), back)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)

                return _coconut_tail_call_of(_build)(back)  #137 (line in Coconut source)

        if not _coconut_match_check_5:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("middle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("back" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("middle")  #138 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("back")  #138 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 0):  #138 (line in Coconut source)
                    _coconut_match_set_name_middle = _coconut_match_temp_43  #138 (line in Coconut source)
                    _coconut_match_set_name_back = _coconut_match_temp_44  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_5 = True  #138 (line in Coconut source)
            if _coconut_match_check_5:  #138 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #138 (line in Coconut source)
                back = _coconut_match_set_name_back  #138 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #138 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), middle, back)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #138 (line in Coconut source)

                _coconut_where_node_0, _coconut_where_rest_0 = _uncons(middle)  #139 (line in Coconut source)
                return _coconut_tail_call_of(_deep)(_coconut_where_node_0.items, _coconut_where_rest_0, back)  #138 (line in Coconut source)


        if not _coconut_match_check_5:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("front" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("middle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("back" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("front")  #140 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("middle")  #140 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("back")  #140 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_match_temp_45  #140 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_match_temp_46  #140 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_match_temp_47  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_5 = True  #140 (line in Coconut source)
            if _coconut_match_check_5:  #140 (line in Coconut source)
                front = _coconut_match_set_name_front  #140 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #140 (line in Coconut source)
                back = _coconut_match_set_name_back  #140 (line in Coconut source)

                return _coconut_tail_call_of(_deep)(front, middle, back)  #140 (line in Coconut source)



        if _coconut_match_check_5 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _deep_front', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _deep_back(front: _Digit, middle: _Tree, back: _Digit) -> _Tree:  #143 (line in Coconut source)
        """_deep, for a back that might have nothing in it."""  #143 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((back,)))  #146 (line in Coconut source)
        _coconut_case_item_1 = back  #146 (line in Coconut source)
        if _coconut.isinstance(middle, _Empty) and _coconut.bool():  #146 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #146 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 0  #146 (line in Coconut source)
            return _build(front)  #146 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((back,)))  #147 (line in Coconut source)
        if _coconut.isinstance(back, _coconut.abc.Sequence) and not _coconut.isinstance(back, (_coconut.str, _coconut.bytes)) and _coconut.len(back) == 0:  #147 (line in Coconut source)
            _coconut_case_middle_5 = _coconut_sentinel  #147 (line in Coconut source)
            _coconut_where_rest_1, _coconut_where_node_1 = _unsnoc(_coconut_case_middle_5)  #148 (line in Coconut source)
            return _deep(front, _coconut_where_rest_1, _coconut_where_node_1.items)  #147 (line in Coconut source)

        return _deep(front, middle, back)  #149 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('0 front, middle, back', {"front": '_Digit', "middle": '_Tree', "back": '_Digit', "return": '_Tree'})  #143 (line in Coconut source)
    def _deep_back(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """_deep, for a back that might have nothing in it."""  #143 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_6:  #146 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("front" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #146 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #146 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_48, _Empty)) and ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 0):  #146 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is _Empty and _coconut.len(_coconut_match_temp_48) == 0 else _coconut_match_data_fields(_coconut_match_temp_48, _Empty, '_Empty', 0)  #146 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_6 = True  #146 (line in Coconut source)
            if _coconut_match_check_6:  #146 (line in Coconut source)
                front = _coconut_match_set_name_front  #146 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #146 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(front, _Empty(), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)

                return _coconut_tail_call_of(_build)(front)  #146 (line in Coconut source)

        if not _coconut_match_check_6:  #147 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("front" not in _coconut_match_kwargs) and ("middle" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_match_args[1]  #147 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #147 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_51, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_51) == 0):  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_6 = True  #147 (line in Coconut source)
            if _coconut_match_check_6:  #147 (line in Coconut source)
                front = _coconut_match_set_name_front  #147 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #147 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #147 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(front, middle, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)

                _coconut_where_rest_1, _coconut_where_node_1 = _unsnoc(middle)  #148 (line in Coconut source)
                return _coconut_tail_call_of(_deep)(front, _coconut_where_rest_1, _coconut_where_node_1.items)  #147 (line in Coconut source)


        if not _coconut_match_check_6:  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("front" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("middle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("back" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("front")  #149 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("middle")  #149 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("back")  #149 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_match_temp_52  #149 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_match_temp_53  #149 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_match_temp_54  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_6 = True  #149 (line in Coconut source)
            if _coconut_match_check_6:  #149 (line in Coconut source)
                front = _coconut_match_set_name_front  #149 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #149 (line in Coconut source)
                back = _coconut_match_set_name_back  #149 (line in Coconut source)

                return _coconut_tail_call_of(_deep)(front, middle, back)  #149 (line in Coconut source)



        if _coconut_match_check_6 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _deep_back', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _uncons(tree: _Tree) -> (_coconut.typing.Tuple[T.Any, _Tree]):  #152 (line in Coconut source)
        """The first element of a tree that has one, and the rest."""  #152 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #152 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #152 (line in Coconut source)
                pass  #152 (line in Coconut source)
            else:  #152 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #152 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #155 (line in Coconut source)
            return error("empty tree")  #155 (line in Coconut source)
        if _coconut.isinstance(tree, _Single):  #156 (line in Coconut source)
            x = tree.x  #156 (line in Coconut source)
            return (x, _empty)  #156 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep):  #157 (line in Coconut source)
            front = tree.front  #157 (line in Coconut source)
            middle = tree.middle  #157 (line in Coconut source)
            back = tree.back  #157 (line in Coconut source)
            return (front[0], _deep_front(front[1:], middle, back))  #158 (line in Coconut source)


        raise _coconut.NotImplementedError  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": '(_coconut.typing.Tuple[T.Any, _Tree])'})  #152 (line in Coconut source)
    def _uncons(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """The first element of a tree that has one, and the rest."""  #152 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        if not _coconut_match_check_7:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, _Empty):  #155 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is _Empty and _coconut.len(_coconut_match_temp_55) == 0 else _coconut_match_data_fields(_coconut_match_temp_55, _Empty, '_Empty', 0)  #155 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_7 = True  #155 (line in Coconut source)
            if _coconut_match_check_7:  #155 (line in Coconut source)

                return _coconut_tail_call_of(error)("empty tree")  #155 (line in Coconut source)

        if not _coconut_match_check_7:  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, _Single):  #156 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is _Single and _coconut.len(_coconut_match_temp_57) == 1 else _coconut_match_data_fields(_coconut_match_temp_57, _Single, '_Single', 1)  #156 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_58[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_7 = True  #156 (line in Coconut source)
            if _coconut_match_check_7:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)

                return (x, _empty)  #156 (line in Coconut source)

        if not _coconut_match_check_7:  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, _Deep):  #157 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is _Deep and _coconut.len(_coconut_match_temp_59) == 4 else _coconut_match_data_fields(_coconut_match_temp_59, _Deep, '_Deep', 4)  #157 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_60[1]  #157 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_60[2]  #157 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_60[3]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_7 = True  #157 (line in Coconut source)
            if _coconut_match_check_7:  #157 (line in Coconut source)
                front = _coconut_match_set_name_front  #157 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #157 (line in Coconut source)
                back = _coconut_match_set_name_back  #157 (line in Coconut source)

                return (front[0], _deep_front(front[1:], middle, back))  #158 (line in Coconut source)



        if _coconut_match_check_7 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _uncons', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)




if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _unsnoc(tree: _Tree) -> (_coconut.typing.Tuple[_Tree, T.Any]):  #162 (line in Coconut source)
        """The last element of a tree that has one, after the rest."""  #162 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #162 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #162 (line in Coconut source)
                pass  #162 (line in Coconut source)
            else:  #162 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #162 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #165 (line in Coconut source)
            return error("empty tree")  #165 (line in Coconut source)
        if _coconut.isinstance(tree, _Single):  #166 (line in Coconut source)
            x = tree.x  #166 (line in Coconut source)
            return (_empty, x)  #166 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep):  #167 (line in Coconut source)
            front = tree.front  #167 (line in Coconut source)
            middle = tree.middle  #167 (line in Coconut source)
            back = tree.back  #168 (line in Coconut source)
            return (_deep_back(front, middle, back[:-1]), back[-1])  #168 (line in Coconut source)


        raise _coconut.NotImplementedError  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": '(_coconut.typing.Tuple[_Tree, T.Any])'})  #162 (line in Coconut source)
    def _unsnoc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """The last element of a tree that has one, after the rest."""  #162 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        if not _coconut_match_check_8:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, _Empty):  #165 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is _Empty and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, _Empty, '_Empty', 0)  #165 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_8 = True  #165 (line in Coconut source)
            if _coconut_match_check_8:  #165 (line in Coconut source)

                return _coconut_tail_call_of(error)("empty tree")  #165 (line in Coconut source)

        if not _coconut_match_check_8:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, _Single):  #166 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is _Single and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, _Single, '_Single', 1)  #166 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_64[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_8 = True  #166 (line in Coconut source)
            if _coconut_match_check_8:  #166 (line in Coconut source)
                x = _coconut_match_set_name_x  #166 (line in Coconut source)

                return (_empty, x)  #166 (line in Coconut source)

        if not _coconut_match_check_8:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, _Deep):  #167 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is _Deep and _coconut.len(_coconut_match_temp_65) == 4 else _coconut_match_data_fields(_coconut_match_temp_65, _Deep, '_Deep', 4)  #167 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_66[1]  #167 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_66[2]  #167 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_66[3]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_8 = True  #167 (line in Coconut source)
            if _coconut_match_check_8:  #167 (line in Coconut source)
                front = _coconut_match_set_name_front  #167 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #167 (line in Coconut source)
                back = _coconut_match_set_name_back  #167 (line in Coconut source)

                return (_deep_back(front, middle, back[:-1]), back[-1])  #168 (line in Coconut source)



        if _coconut_match_check_8 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unsnoc', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)




if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _join(left: _Tree, between: _Digit, right: _Tree) -> _Tree:  #172 (line in Coconut source)
        """Two trees, with some elements in between."""  #172 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #172 (line in Coconut source)
            if _coconut.isinstance(left, _Empty) or _coconut.isinstance(left, _Single):  #172 (line in Coconut source)
                pass  #172 (line in Coconut source)
            elif _coconut.isinstance(left, _Deep):  #172 (line in Coconut source)
                _coconut.match_unhandled(left)  #172 (line in Coconut source)
                if _coconut.isinstance(right, _Empty) or _coconut.isinstance(right, _Single) or _coconut.isinstance(right, _Deep):  #172 (line in Coconut source)
                    pass  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut.match_must_be_total(right)  #172 (line in Coconut source)
            else:  #172 (line in Coconut source)
                _coconut.match_unhandled(left)  #172 (line in Coconut source)
                if _coconut.isinstance(right, _Empty) or _coconut.isinstance(right, _Single):  #172 (line in Coconut source)
                    pass  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut.match_must_be_total(right)  #172 (line in Coconut source)
        if _coconut.isinstance(left, _Empty):  #175 (line in Coconut source)
            return reduce(flip(_cons), reversed(between), right)  #175 (line in Coconut source)
        if _coconut.isinstance(right, _Empty):  #176 (line in Coconut source)
            return reduce(_snoc, between, left)  #176 (line in Coconut source)
        if _coconut.isinstance(left, _Single):  #177 (line in Coconut source)
            _coconut_case_x_0 = left.x  #177 (line in Coconut source)
            return _cons(_coconut_case_x_0, _join(_empty, between, right))  #177 (line in Coconut source)
        if _coconut.isinstance(right, _Single):  #178 (line in Coconut source)
            _coconut_case_x_1 = right.x  #178 (line in Coconut source)
            return _snoc(_join(left, between, _empty), _coconut_case_x_1)  #178 (line in Coconut source)
        if _coconut.isinstance(left, _Deep) and _coconut.isinstance(right, _Deep):  #180 (line in Coconut source)
            total1 = left.total  #180 (line in Coconut source)
            front = left.front  #180 (line in Coconut source)
            middle1 = left.middle  #182 (line in Coconut source)
            back1 = left.back  #182 (line in Coconut source)
            total2 = right.total  #182 (line in Coconut source)
            front2 = right.front  #182 (line in Coconut source)
            middle2 = right.middle  #182 (line in Coconut source)
            back = right.back  #182 (line in Coconut source)
            return _Deep((mappend)((mappend)(total1, _total(  #184 (line in Coconut source)
                    between)),  #185 (line in Coconut source)
                total2) if between else (mappend)(total1, total2),  #186 (line in Coconut source)
                front,  #187 (line in Coconut source)
                _join(middle1, _nodes(back1 + between + front2), middle2),  #188 (line in Coconut source)
                back)  #189 (line in Coconut source)


        raise _coconut.NotImplementedError  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('0 left, between, right', {"left": '_Tree', "between": '_Digit', "right": '_Tree', "return": '_Tree'})  #172 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """Two trees, with some elements in between."""  #172 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_9:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("between" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("right" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("between")  #175 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("right")  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, _Empty):  #175 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is _Empty and _coconut.len(_coconut_match_temp_67) == 0 else _coconut_match_data_fields(_coconut_match_temp_67, _Empty, '_Empty', 0)  #175 (line in Coconut source)
                    _coconut_match_set_name_between = _coconut_match_temp_68  #175 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_69  #175 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_9 = True  #175 (line in Coconut source)
            if _coconut_match_check_9:  #175 (line in Coconut source)
                between = _coconut_match_set_name_between  #175 (line in Coconut source)
                right = _coconut_match_set_name_right  #175 (line in Coconut source)

                return reduce(flip(_cons), reversed(between), right)  #175 (line in Coconut source)

        if not _coconut_match_check_9:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left" not in _coconut_match_kwargs) and ("between" not in _coconut_match_kwargs):  #176 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_match_args[1]  #176 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, _Empty):  #176 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is _Empty and _coconut.len(_coconut_match_temp_71) == 0 else _coconut_match_data_fields(_coconut_match_temp_71, _Empty, '_Empty', 0)  #176 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_9 = True  #176 (line in Coconut source)
            if _coconut_match_check_9:  #176 (line in Coconut source)
                left = _coconut_match_set_name_left  #176 (line in Coconut source)
                between = _coconut_match_set_name_between  #176 (line in Coconut source)

                return reduce(_snoc, between, left)  #176 (line in Coconut source)

        if not _coconut_match_check_9:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("between" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("right" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("between")  #177 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("right")  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, _Single):  #177 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is _Single and _coconut.len(_coconut_match_temp_73) == 1 else _coconut_match_data_fields(_coconut_match_temp_73, _Single, '_Single', 1)  #177 (line in Coconut source)
                    _coconut_match_set_name_between = _coconut_match_temp_74  #177 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_75  #177 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_76[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_9 = True  #177 (line in Coconut source)
            if _coconut_match_check_9:  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)
                between = _coconut_match_set_name_between  #177 (line in Coconut source)
                right = _coconut_match_set_name_right  #177 (line in Coconut source)

                return _coconut_tail_call_of(_cons)(x, _join(_empty, between, right))  #177 (line in Coconut source)

        if not _coconut_match_check_9:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left" not in _coconut_match_kwargs) and ("between" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_match_args[1]  #178 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, _Single):  #178 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is _Single and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, _Single, '_Single', 1)  #178 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_78[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_9 = True  #178 (line in Coconut source)
            if _coconut_match_check_9:  #178 (line in Coconut source)
                left = _coconut_match_set_name_left  #178 (line in Coconut source)
                between = _coconut_match_set_name_between  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)

                return _coconut_tail_call_of(_snoc)(_join(left, between, _empty), x)  #178 (line in Coconut source)

        if not _coconut_match_check_9:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("between" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_match_args[1]  #179 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2]  #179 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_79, _Deep)) and (_coconut.isinstance(_coconut_match_temp_80, _Deep)):  #179 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is _Deep and _coconut.len(_coconut_match_temp_79) == 4 else _coconut_match_data_fields(_coconut_match_temp_79, _Deep, '_Deep', 4)  #179 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_80 if _coconut_type(_coconut_match_temp_80) is _Deep and _coconut.len(_coconut_match_temp_80) == 4 else _coconut_match_data_fields(_coconut_match_temp_80, _Deep, '_Deep', 4)  #179 (line in Coconut source)
                    if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_82 is not None):  #179 (line in Coconut source)
                        _coconut_match_set_name_total1 = _coconut_match_temp_81[0]  #179 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_81[1]  #179 (line in Coconut source)
                        _coconut_match_set_name_middle1 = _coconut_match_temp_81[2]  #179 (line in Coconut source)
                        _coconut_match_set_name_back1 = _coconut_match_temp_81[3]  #179 (line in Coconut source)
                        _coconut_match_set_name_total2 = _coconut_match_temp_82[0]  #179 (line in Coconut source)
                        _coconut_match_set_name_front2 = _coconut_match_temp_82[1]  #179 (line in Coconut source)
                        _coconut_match_set_name_middle2 = _coconut_match_temp_82[2]  #179 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_82[3]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_9 = True  #179 (line in Coconut source)
            if _coconut_match_check_9:  #179 (line in Coconut source)
                total1 = _coconut_match_set_name_total1  #179 (line in Coconut source)
                front = _coconut_match_set_name_front  #179 (line in Coconut source)
                middle1 = _coconut_match_set_name_middle1  #179 (line in Coconut source)
                back1 = _coconut_match_set_name_back1  #179 (line in Coconut source)
                between = _coconut_match_set_name_between  #179 (line in Coconut source)
                total2 = _coconut_match_set_name_total2  #179 (line in Coconut source)
                front2 = _coconut_match_set_name_front2  #179 (line in Coconut source)
                middle2 = _coconut_match_set_name_middle2  #179 (line in Coconut source)
                back = _coconut_match_set_name_back  #179 (line in Coconut source)

                return _Deep((mappend)((mappend)(total1, _total(  #184 (line in Coconut source)
                        between)),  #185 (line in Coconut source)
                    total2) if between else (mappend)(total1, total2),  #186 (line in Coconut source)
                    front,  #187 (line in Coconut source)
                    _join(middle1, _nodes(back1 + between + front2), middle2),  #188 (line in Coconut source)
                    back)  #189 (line in Coconut source)



        if _coconut_match_check_9 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)




if TYPE_CHECKING:  #193 (line in Coconut source)
    def _nodes(xs: _Digit) -> _Digit:  #193 (line in Coconut source)
        """Two or more elements, as nodes."""  #193 (line in Coconut source)

        if len(xs) <= 3:  #196 (line in Coconut source)
            return (_node(*xs),)  #196 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #197 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 4:  #197 (line in Coconut source)
            a = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            b = xs[1]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            c = xs[2]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            d = xs[3]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            return (_node(a, b), _node(c, d))  #197 (line in Coconut source)
        _coconut_case_xs_0 = _coconut_sentinel  #198 (line in Coconut source)
        return (_node(*_coconut_case_xs_0[:3]), *_nodes(_coconut_case_xs_0[3:]))  #198 (line in Coconut source)


else:  #193 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": '_Digit', "return": '_Digit'})  #193 (line in Coconut source)
    def _nodes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)
        """Two or more elements, as nodes."""  #193 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #193 (line in Coconut source)
        if not _coconut_match_check_10:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #196 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_83  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_10 = True  #196 (line in Coconut source)
            if _coconut_match_check_10:  #196 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #196 (line in Coconut source)
                if len(xs) <= 3:  #196 (line in Coconut source)

                    return (_node(*xs),)  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_10 = False  #196 (line in Coconut source)

        if not _coconut_match_check_10:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 1:  #197 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0]  #197 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_84, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_84) == 4):  #197 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_84[0]  #197 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_84[1]  #197 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_84[2]  #197 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_84[3]  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_10 = True  #197 (line in Coconut source)
            if _coconut_match_check_10:  #197 (line in Coconut source)
                a = _coconut_match_set_name_a  #197 (line in Coconut source)
                b = _coconut_match_set_name_b  #197 (line in Coconut source)
                c = _coconut_match_set_name_c  #197 (line in Coconut source)
                d = _coconut_match_set_name_d  #197 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types)):  #197 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((a, b, c, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)

                return (_node(a, b), _node(c, d))  #197 (line in Coconut source)

        if not _coconut_match_check_10:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #198 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_85  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_10 = True  #198 (line in Coconut source)
            if _coconut_match_check_10:  #198 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #198 (line in Coconut source)

                return (_node(*xs[:3]), *_nodes(xs[3:]))  #198 (line in Coconut source)



        if _coconut_match_check_10 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nodes', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




if TYPE_CHECKING:  #201 (line in Coconut source)
    def _map_tree(func: _coconut.typing.Callable[[T.Any], T.Any], tree: _Tree) -> _Tree:  #201 (line in Coconut source)
        """Changes the elements without measuring the new ones."""  #201 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #201 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #201 (line in Coconut source)
                pass  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #201 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #204 (line in Coconut source)
            return _empty  #204 (line in Coconut source)
        if _coconut.isinstance(tree, _Single):  #205 (line in Coconut source)
            x = tree.x  #205 (line in Coconut source)
            return _Single(func(x))  #205 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep):  #206 (line in Coconut source)
            total = tree.total  #206 (line in Coconut source)
            front = tree.front  #206 (line in Coconut source)
            middle = tree.middle  #206 (line in Coconut source)
            back = tree.back  #206 (line in Coconut source)
            _coconut_where_new_front_0 = tuple(map(func, front))  #209 (line in Coconut source)
            _coconut_where_new_middle_0 = _map_tree(  #210 (line in Coconut source)
                lambda node: _Node(node.total, tuple(map(func, node.items))), middle)  #211 (line in Coconut source)


            # Searching. found(before, after) is whether what's being looked for is in what
            #  comes before some point, given the measures of what's on each side of it, of
            #  which after is a function, since most searches have no use for it.

            return _Deep(total, _coconut_where_new_front_0, _coconut_where_new_middle_0, tuple(map(func, back)))  #208 (line in Coconut source)

        raise _coconut.NotImplementedError  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_match_params('2 func, tree', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "tree": '_Tree', "return": '_Tree'})  #201 (line in Coconut source)
    def _map_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """Changes the elements without measuring the new ones."""  #201 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_11:  #204 (line in Coconut source)
            if _coconut_match_args_len == 2:  #204 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, _Empty):  #204 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_86 if _coconut_type(_coconut_match_temp_86) is _Empty and _coconut.len(_coconut_match_temp_86) == 0 else _coconut_match_data_fields(_coconut_match_temp_86, _Empty, '_Empty', 0)  #204 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_11 = True  #204 (line in Coconut source)
            if _coconut_match_check_11:  #204 (line in Coconut source)

                return _empty  #204 (line in Coconut source)

        if not _coconut_match_check_11:  #205 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #205 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #205 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1]  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, _Single):  #205 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _Single and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, _Single, '_Single', 1)  #205 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #205 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_89[0]  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_11 = True  #205 (line in Coconut source)
            if _coconut_match_check_11:  #205 (line in Coconut source)
                func = _coconut_match_set_name_func  #205 (line in Coconut source)
                x = _coconut_match_set_name_x  #205 (line in Coconut source)

                return _Single(func(x))  #205 (line in Coconut source)

        if not _coconut_match_check_11:  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #206 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, _Deep):  #206 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is _Deep and _coconut.len(_coconut_match_temp_90) == 4 else _coconut_match_data_fields(_coconut_match_temp_90, _Deep, '_Deep', 4)  #206 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_91[0]  #206 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_91[1]  #206 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_91[2]  #206 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_91[3]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_11 = True  #206 (line in Coconut source)
            if _coconut_match_check_11:  #206 (line in Coconut source)
                func = _coconut_match_set_name_func  #206 (line in Coconut source)
                total = _coconut_match_set_name_total  #206 (line in Coconut source)
                front = _coconut_match_set_name_front  #206 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #206 (line in Coconut source)
                back = _coconut_match_set_name_back  #206 (line in Coconut source)
                # (in order, for unsafeTraverse)
                _coconut_where_new_front_0 = tuple(map(func, front))  #209 (line in Coconut source)
                _coconut_where_new_middle_0 = _map_tree(  #210 (line in Coconut source)
                    lambda node: _Node(node.total, tuple(map(func, node.items))), middle)  #211 (line in Coconut source)






                return _Deep(total, _coconut_where_new_front_0, _coconut_where_new_middle_0, tuple(map(func, back)))  #208 (line in Coconut source)


        if _coconut_match_check_11 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_tree', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




if TYPE_CHECKING:  #219 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[], T.Any]], bool]')  # type: _coconut.typing.TypeAlias  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[], T.Any]], bool]', _coconut.globals())  #219 (line in Coconut source)



def _search_digit(  #222 (line in Coconut source)
    found: _Found,  #223 (line in Coconut source)
    before: T.Any,  #224 (line in Coconut source)
    xs: _Digit,  #225 (line in Coconut source)
    after: _coconut.typing.Callable[[], T.Any]) -> (  #226 (line in Coconut source)
    _coconut.typing.Tuple[_Digit, T.Any, _Digit]):  #227 (line in Coconut source)
    _coconut_where_totals_0 = tuple(scan(mappend, map(measure, xs), before))[1:]  #229 (line in Coconut source)
    _coconut_where_rest_2 = lambda j: (mappend)(_total(xs[j + 1:]), after())  #230 (line in Coconut source)
    _coconut_where_i_0 = next(  #231 (line in Coconut source)
        (j for j in range(len(xs) - 1) if found(_coconut_where_totals_0[j], lambda: _coconut_where_rest_2(j))),  #232 (line in Coconut source)
        len(xs) - 1)  #233 (line in Coconut source)


    return xs[:_coconut_where_i_0], xs[_coconut_where_i_0], xs[_coconut_where_i_0 + 1:]  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search_digit)  #222 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def _search_tree(found: _Found, before: T.Any, tree: _Tree, after: _coconut.typing.Callable[[], T.Any]) -> (_coconut.typing.Tuple[_Tree, T.Any, _Tree]):  #237 (line in Coconut source)
        """What comes before what's being looked for, that element, and what comes after it."""  #237 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #237 (line in Coconut source)
            if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #237 (line in Coconut source)
                pass  #237 (line in Coconut source)
            else:  #237 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #237 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty):  #245 (line in Coconut source)
            return error("empty tree")  #245 (line in Coconut source)
        if _coconut.isinstance(tree, _Single):  #246 (line in Coconut source)
            x = tree.x  #246 (line in Coconut source)
            return (_empty, x, _empty)  #246 (line in Coconut source)
        if _coconut.isinstance(tree, _Deep):  #247 (line in Coconut source)
            front = tree.front  #247 (line in Coconut source)
            middle = tree.middle  #247 (line in Coconut source)
            back = tree.back  #247 (line in Coconut source)
            after_middle = lambda: (mappend)(_total(back), after())  #248 (line in Coconut source)
            before_middle = (mappend)(before, _total(front))  #249 (line in Coconut source)
            if found(before_middle, lambda: (mappend)(_measure_tree(middle), after_middle())):  #250 (line in Coconut source)
                l1, x1, r1 = _search_digit(  #251 (line in Coconut source)
                    found,  #252 (line in Coconut source)
                    before,  #253 (line in Coconut source)
                    front,  #254 (line in Coconut source)
                    lambda: (mappend)(_measure_tree(middle), after_middle()))  #255 (line in Coconut source)
                return (_build(l1), x1, _deep_front(r1, middle, back))  #257 (line in Coconut source)
            before_back = (mappend)(before_middle, _measure_tree(middle))  #258 (line in Coconut source)
            if (_coconut.isinstance)(middle, _Empty) or not found(before_back, after_middle):  #259 (line in Coconut source)
                l2, x2, r2 = _search_digit(found, before_back, back, after)  #260 (line in Coconut source)
                return (_deep_back(front, middle, l2), x2, _build(r2))  #261 (line in Coconut source)
            lefts, node, rights = _search_tree(found, before_middle, middle, after_middle)  #262 (line in Coconut source)
            l3, x3, r3 = _search_digit(  #263 (line in Coconut source)
                found,  #264 (line in Coconut source)
                (mappend)(before_middle, _measure_tree(lefts)),  #265 (line in Coconut source)
                node.items,  #266 (line in Coconut source)
                lambda: (mappend)(_measure_tree(rights), after_middle()))  #267 (line in Coconut source)
            return (_deep_back(front, lefts, l3), x3, _deep_front(r3, rights, back))  #269 (line in Coconut source)


        # Trees:


        raise _coconut.NotImplementedError  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    @_coconut_match_params('3 found, before, tree, after', {"found": '_Found', "before": 'T.Any', "tree": '_Tree', "after": '_coconut.typing.Callable[[], T.Any]', "return": '(_coconut.typing.Tuple[_Tree, T.Any, _Tree])'})  #237 (line in Coconut source)
    def _search_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)
        """What comes before what's being looked for, that element, and what comes after it."""  #237 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        if not _coconut_match_check_12:  #245 (line in Coconut source)
            if _coconut_match_args_len == 4:  #245 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, _Empty):  #245 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is _Empty and _coconut.len(_coconut_match_temp_92) == 0 else _coconut_match_data_fields(_coconut_match_temp_92, _Empty, '_Empty', 0)  #245 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_12 = True  #245 (line in Coconut source)
            if _coconut_match_check_12:  #245 (line in Coconut source)

                return _coconut_tail_call_of(error)("empty tree")  #245 (line in Coconut source)

        if not _coconut_match_check_12:  #246 (line in Coconut source)
            if _coconut_match_args_len == 4:  #246 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[2]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, _Single):  #246 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_temp_94 if _coconut_type(_coconut_match_temp_94) is _Single and _coconut.len(_coconut_match_temp_94) == 1 else _coconut_match_data_fields(_coconut_match_temp_94, _Single, '_Single', 1)  #246 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_95[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_12 = True  #246 (line in Coconut source)
            if _coconut_match_check_12:  #246 (line in Coconut source)
                x = _coconut_match_set_name_x  #246 (line in Coconut source)

                return (_empty, x, _empty)  #246 (line in Coconut source)

        if not _coconut_match_check_12:  #247 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("found" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("after" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[0]  #247 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #247 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[2]  #247 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("after")  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, _Deep):  #247 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_temp_96 if _coconut_type(_coconut_match_temp_96) is _Deep and _coconut.len(_coconut_match_temp_96) == 4 else _coconut_match_data_fields(_coconut_match_temp_96, _Deep, '_Deep', 4)  #247 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_97  #247 (line in Coconut source)
                    if _coconut_match_temp_98 is not None:  #247 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_98[1]  #247 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_98[2]  #247 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_98[3]  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_12 = True  #247 (line in Coconut source)
            if _coconut_match_check_12:  #247 (line in Coconut source)
                found = _coconut_match_set_name_found  #247 (line in Coconut source)
                before = _coconut_match_set_name_before  #247 (line in Coconut source)
                front = _coconut_match_set_name_front  #247 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #247 (line in Coconut source)
                back = _coconut_match_set_name_back  #247 (line in Coconut source)
                after = _coconut_match_set_name_after  #247 (line in Coconut source)

                after_middle = lambda: (mappend)(_total(back), after())  #248 (line in Coconut source)
                before_middle = (mappend)(before, _total(front))  #249 (line in Coconut source)
                if found(before_middle, lambda: (mappend)(_measure_tree(middle), after_middle())):  #250 (line in Coconut source)
                    l1, x1, r1 = _search_digit(  #251 (line in Coconut source)
                        found,  #252 (line in Coconut source)
                        before,  #253 (line in Coconut source)
                        front,  #254 (line in Coconut source)
                        lambda: (mappend)(_measure_tree(middle), after_middle()))  #255 (line in Coconut source)
                    return (_build(l1), x1, _deep_front(r1, middle, back))  #257 (line in Coconut source)
                before_back = (mappend)(before_middle, _measure_tree(middle))  #258 (line in Coconut source)
                if (_coconut.isinstance)(middle, _Empty) or not found(before_back, after_middle):  #259 (line in Coconut source)
                    l2, x2, r2 = _search_digit(found, before_back, back, after)  #260 (line in Coconut source)
                    return (_deep_back(front, middle, l2), x2, _build(r2))  #261 (line in Coconut source)
                lefts, node, rights = _search_tree(found, before_middle, middle, after_middle)  #262 (line in Coconut source)
                l3, x3, r3 = _search_digit(  #263 (line in Coconut source)
                    found,  #264 (line in Coconut source)
                    (mappend)(before_middle, _measure_tree(lefts)),  #265 (line in Coconut source)
                    node.items,  #266 (line in Coconut source)
                    lambda: (mappend)(_measure_tree(rights), after_middle()))  #267 (line in Coconut source)
                return (_deep_back(front, lefts, l3), x3, _deep_front(r3, rights, back))  #269 (line in Coconut source)






        if _coconut_match_check_12 is False:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _search_tree', _coconut_match_args, _coconut_match_kwargs)  #237 (line in Coconut source)




_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #276 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #276 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #312 (line in Coconut source)
if TYPE_CHECKING:  #276 (line in Coconut source)
    class _coconut_data_fields_FingerTree(_coconut.data_own.lt, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #276 (line in Coconut source)
        __match_args__ = ('tree',)  #276 (line in Coconut source)
        def __new__(cls, tree: 'T.Any') -> 'FingerTree[_coconut.typing.Any, _coconut.typing.Any]':  #276 (line in Coconut source)
            raise _coconut.NotImplementedError()  #276 (line in Coconut source)
        @_coconut.property  #276 (line in Coconut source)
        def tree(self) -> 'T.Any':  #276 (line in Coconut source)
            raise _coconut.NotImplementedError()  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    class _coconut_data_fields_FingerTree(_coconut.NamedTuple("FingerTree", [("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #276 (line in Coconut source)
        __slots__ = ()  #276 (line in Coconut source)
@derive_data_methods  #275 (line in Coconut source)
class FingerTree(_coconut_data_fields_FingerTree[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #276 (line in Coconut source)
    """
    data FingerTree v a
    -- elements of type a, whose measures are of type v
    """  #280 (line in Coconut source)

    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('tree',)  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        tree: T.Any  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #276 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)

    @_coconut_tco  #282 (line in Coconut source)
    def __measure__(self) -> _coconut_typevar_V_0:  #282 (line in Coconut source)
        return _coconut_tail_call_of(_measure_tree)(self.tree)  #282 (line in Coconut source)


    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #284 (line in Coconut source)
        return iter(_items(self.tree))  #284 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #286 (line in Coconut source)
        return list(_items(self.tree))  #286 (line in Coconut source)


    def __len__(self) -> int:  #288 (line in Coconut source)
        return len(self.__toList__())  #288 (line in Coconut source)


    def __bool__(self) -> bool:  #290 (line in Coconut source)
        return not (_coconut.isinstance)(self.tree, _Empty)  #290 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #292 (line in Coconut source)
        return self.__toList__()[i]  #292 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #294 (line in Coconut source)
        return x in self.__toList__()  #294 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #296 (line in Coconut source)
        return (isinstance)(other, FingerTree) and self.__toList__() == other.__toList__()  #297 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #299 (line in Coconut source)
        return self.__toList__() < other.__toList__()  #299 (line in Coconut source)


    def __hash__(self) -> int:  #301 (line in Coconut source)
        return hash(tuple(self))  #301 (line in Coconut source)


    def __repr__(self) -> str:  #303 (line in Coconut source)
        return f"fromList({self.__toList__()!r})"  #303 (line in Coconut source)


    @_coconut_tco  #305 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #305 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #305 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, self.__toList__()), (showString("fromList "), 0, False)))  #306 (line in Coconut source)


    @staticmethod  #309 (line in Coconut source)
    def __mempty__() -> FingerTree[T.Any, T.Any]:  #310 (line in Coconut source)
        return empty  #310 (line in Coconut source)


    @_coconut_tco  #312 (line in Coconut source)
    def __mappend__(self, other: FingerTree[_coconut_typevar_V_0, _coconut_typevar_B_0]) -> FingerTree[_coconut_typevar_V_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #312 (line in Coconut source)
        return _coconut_tail_call_of(append)(self, other)  #315 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #312 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #318 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ViewL: 'ViewL[_coconut.typing.Any, _coconut.typing.Any]'  #318 (line in Coconut source)
class _coconut_union_ViewL(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #318 (line in Coconut source)
    """
    data ViewL s a = EmptyL | a :< s a
    -- the view of a sequence from its left end
    """  #322 (line in Coconut source)
    __slots__ = ()  #318 (line in Coconut source)
    if TYPE_CHECKING:  #318 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #318 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any, _coconut.typing.Any]]]'  #318 (line in Coconut source)
    else:  #318 (line in Coconut source)
        _coconut_union_variants = ('EmptyL', 'ConsL')  #318 (line in Coconut source)

    if TYPE_CHECKING:  #326 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[EmptyL[_coconut_typevar_S_0, _coconut_typevar_A_1], ConsL[_coconut_typevar_S_0, _coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]) -> ViewL[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #326 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #326 (line in Coconut source)
                if _coconut.isinstance(self, EmptyL) or _coconut.isinstance(self, ConsL):  #326 (line in Coconut source)
                    pass  #326 (line in Coconut source)
                else:  #326 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #326 (line in Coconut source)
            if _coconut.isinstance(self, EmptyL):  #328 (line in Coconut source)
                _coconut_case_self_0 = self  #328 (line in Coconut source)
                return _coconut_case_self_0  #328 (line in Coconut source)
            if _coconut.isinstance(self, ConsL):  #329 (line in Coconut source)
                x = self.head  #329 (line in Coconut source)
                xs = self.tail  #329 (line in Coconut source)
                return ConsL(func(x), fmap(func, xs))  #329 (line in Coconut source)


            raise _coconut.NotImplementedError  #326 (line in Coconut source)
    else:  #326 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]', "return": 'ViewL[T.Any, T.Any]'}, classdict=_coconut.locals())  #326 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #326 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #326 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #326 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
            if not _coconut_match_check_13:  #328 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #328 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[0]  #328 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_99, EmptyL):  #328 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_match_temp_99 if _coconut_type(_coconut_match_temp_99) is EmptyL and _coconut.len(_coconut_match_temp_99) == 0 else _coconut_match_data_fields(_coconut_match_temp_99, EmptyL, 'EmptyL', 0)  #328 (line in Coconut source)
                        if _coconut_match_temp_100 is not None:  #328 (line in Coconut source)
                            if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                _coconut_match_check_13 = True  #328 (line in Coconut source)
                if _coconut_match_check_13:  #328 (line in Coconut source)
                    self = _coconut_match_set_name_self  #328 (line in Coconut source)

                    return self  #328 (line in Coconut source)

            if not _coconut_match_check_13:  #329 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[0]  #329 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_101, ConsL):  #329 (line in Coconut source)
                        _coconut_match_temp_103 = _coconut_match_temp_101 if _coconut_type(_coconut_match_temp_101) is ConsL and _coconut.len(_coconut_match_temp_101) == 2 else _coconut_match_data_fields(_coconut_match_temp_101, ConsL, 'ConsL', 2)  #329 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_102  #329 (line in Coconut source)
                        if _coconut_match_temp_103 is not None:  #329 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_103[0]  #329 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_103[1]  #329 (line in Coconut source)
                            if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                _coconut_match_check_13 = True  #329 (line in Coconut source)
                if _coconut_match_check_13:  #329 (line in Coconut source)
                    x = _coconut_match_set_name_x  #329 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #329 (line in Coconut source)
                    func = _coconut_match_set_name_func  #329 (line in Coconut source)

                    return ConsL(func(x), fmap(func, xs))  #329 (line in Coconut source)



            if _coconut_match_check_13 is False:  #326 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #318 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ViewL = _coconut.class_named(_coconut_py_str('ViewL'))(_coconut_union_ViewL)  #318 (line in Coconut source)
class EmptyL(_coconut_union_ViewL[_coconut_typevar_S_0, _coconut_typevar_A_1], _coconut.collections.namedtuple("EmptyL", ()), _coconut.union_variant):  #323 (line in Coconut source)
    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ()  #323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)

if TYPE_CHECKING:  #324 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.Tuple['_coconut_typevar_A_1', '_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #324 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #324 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_1', tail: '_coconut_typevar_S_0'):  #324 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #324 (line in Coconut source)
        @_coconut.property  #324 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_1':  #324 (line in Coconut source)
            raise _coconut.NotImplementedError()  #324 (line in Coconut source)
        @_coconut.property  #324 (line in Coconut source)
        def tail(self) -> '_coconut_typevar_S_0':  #324 (line in Coconut source)
            raise _coconut.NotImplementedError()  #324 (line in Coconut source)
else:  #324 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.NamedTuple("ConsL", [("head", '_coconut_typevar_A_1'), ("tail", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #324 (line in Coconut source)
        __slots__ = ()  #324 (line in Coconut source)
class ConsL(_coconut_union_ViewL[_coconut_typevar_S_0, _coconut_typevar_A_1], _coconut_data_fields_ConsL[_coconut_typevar_S_0, _coconut_typevar_A_1], _coconut.union_variant):  #324 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        head: _coconut_typevar_A_1  #324 (line in Coconut source)
        tail: _coconut_typevar_S_0  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #324 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #324 (line in Coconut source)
if TYPE_CHECKING:  #318 (line in Coconut source)
    ViewL: _coconut.typing.TypeAlias = _coconut.typing.Union[EmptyL[_coconut_typevar_S_0, _coconut_typevar_A_1], ConsL[_coconut_typevar_S_0, _coconut_typevar_A_1]]  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    _coconut_union_ViewL.__union_variants__ = (EmptyL, ConsL)  #318 (line in Coconut source)
    _coconut_union_ViewL.__union__ = _coconut_union_ViewL  #318 (line in Coconut source)
    ViewL = _coconut_union_ViewL  #318 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #332 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #332 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ViewR: 'ViewR[_coconut.typing.Any, _coconut.typing.Any]'  #332 (line in Coconut source)
class _coconut_union_ViewR(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #332 (line in Coconut source)
    """
    data ViewR s a = EmptyR | s a :> a
    -- the view of a sequence from its right end
    """  #336 (line in Coconut source)
    __slots__ = ()  #332 (line in Coconut source)
    if TYPE_CHECKING:  #332 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #332 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any, _coconut.typing.Any]]]'  #332 (line in Coconut source)
    else:  #332 (line in Coconut source)
        _coconut_union_variants = ('EmptyR', 'SnocR')  #332 (line in Coconut source)

    if TYPE_CHECKING:  #340 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[EmptyR[_coconut_typevar_S_1, _coconut_typevar_A_2], SnocR[_coconut_typevar_S_1, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]) -> ViewR[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #340 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_10() -> None:  #340 (line in Coconut source)
                if _coconut.isinstance(self, EmptyR) or _coconut.isinstance(self, SnocR):  #340 (line in Coconut source)
                    pass  #340 (line in Coconut source)
                else:  #340 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #340 (line in Coconut source)
            if _coconut.isinstance(self, EmptyR):  #342 (line in Coconut source)
                _coconut_case_self_1 = self  #342 (line in Coconut source)
                return _coconut_case_self_1  #342 (line in Coconut source)
            if _coconut.isinstance(self, SnocR):  #343 (line in Coconut source)
                xs = self.init  #343 (line in Coconut source)
                x = self.last  #343 (line in Coconut source)
                return SnocR(fmap(func, xs), func(x))  #343 (line in Coconut source)


            #: empty :: Measured v a => FingerTree v a
            raise _coconut.NotImplementedError  #340 (line in Coconut source)
    else:  #340 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]', "return": 'ViewR[T.Any, T.Any]'}, classdict=_coconut.locals())  #340 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #340 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #340 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #340 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
            if not _coconut_match_check_14:  #342 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #342 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[0]  #342 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_104, EmptyR):  #342 (line in Coconut source)
                        _coconut_match_temp_105 = _coconut_match_temp_104 if _coconut_type(_coconut_match_temp_104) is EmptyR and _coconut.len(_coconut_match_temp_104) == 0 else _coconut_match_data_fields(_coconut_match_temp_104, EmptyR, 'EmptyR', 0)  #342 (line in Coconut source)
                        if _coconut_match_temp_105 is not None:  #342 (line in Coconut source)
                            if not _coconut_match_kwargs:  #342 (line in Coconut source)
                                _coconut_match_check_14 = True  #342 (line in Coconut source)
                if _coconut_match_check_14:  #342 (line in Coconut source)
                    self = _coconut_match_set_name_self  #342 (line in Coconut source)

                    return self  #342 (line in Coconut source)

            if not _coconut_match_check_14:  #343 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[0]  #343 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #343 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_106, SnocR):  #343 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_temp_106 if _coconut_type(_coconut_match_temp_106) is SnocR and _coconut.len(_coconut_match_temp_106) == 2 else _coconut_match_data_fields(_coconut_match_temp_106, SnocR, 'SnocR', 2)  #343 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_107  #343 (line in Coconut source)
                        if _coconut_match_temp_108 is not None:  #343 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_108[0]  #343 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_108[1]  #343 (line in Coconut source)
                            if not _coconut_match_kwargs:  #343 (line in Coconut source)
                                _coconut_match_check_14 = True  #343 (line in Coconut source)
                if _coconut_match_check_14:  #343 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #343 (line in Coconut source)
                    x = _coconut_match_set_name_x  #343 (line in Coconut source)
                    func = _coconut_match_set_name_func  #343 (line in Coconut source)

                    return SnocR(fmap(func, xs), func(x))  #343 (line in Coconut source)




            if _coconut_match_check_14 is False:  #340 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #340 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #332 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ViewR = _coconut.class_named(_coconut_py_str('ViewR'))(_coconut_union_ViewR)  #332 (line in Coconut source)
class EmptyR(_coconut_union_ViewR[_coconut_typevar_S_1, _coconut_typevar_A_2], _coconut.collections.namedtuple("EmptyR", ()), _coconut.union_variant):  #337 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ()  #337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)

if TYPE_CHECKING:  #338 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.Tuple['_coconut_typevar_S_1', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #338 (line in Coconut source)
        __match_args__ = ('init', 'last')  #338 (line in Coconut source)
        def __new__(cls, init: '_coconut_typevar_S_1', last: '_coconut_typevar_A_2'):  #338 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #338 (line in Coconut source)
        @_coconut.property  #338 (line in Coconut source)
        def init(self) -> '_coconut_typevar_S_1':  #338 (line in Coconut source)
            raise _coconut.NotImplementedError()  #338 (line in Coconut source)
        @_coconut.property  #338 (line in Coconut source)
        def last(self) -> '_coconut_typevar_A_2':  #338 (line in Coconut source)
            raise _coconut.NotImplementedError()  #338 (line in Coconut source)
else:  #338 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.NamedTuple("SnocR", [("init", '_coconut_typevar_S_1'), ("last", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #338 (line in Coconut source)
        __slots__ = ()  #338 (line in Coconut source)
class SnocR(_coconut_union_ViewR[_coconut_typevar_S_1, _coconut_typevar_A_2], _coconut_data_fields_SnocR[_coconut_typevar_S_1, _coconut_typevar_A_2], _coconut.union_variant):  #338 (line in Coconut source)
    __slots__ = ()  #338 (line in Coconut source)
    _coconut_is_data = True  #338 (line in Coconut source)
    __match_args__ = ('init', 'last')  #338 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #338 (line in Coconut source)
    def __eq__(self, other):  #338 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #338 (line in Coconut source)
    def __hash__(self):  #338 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #338 (line in Coconut source)
    if not TYPE_CHECKING:  #338 (line in Coconut source)
        init: _coconut_typevar_S_1  #338 (line in Coconut source)
        last: _coconut_typevar_A_2  #338 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #338 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #338 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #338 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #338 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #338 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #338 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (init, last,) = _coconut.data_field_getters(2)  #338 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #338 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('init', 'last'))  #338 (line in Coconut source)
if TYPE_CHECKING:  #332 (line in Coconut source)
    ViewR: _coconut.typing.TypeAlias = _coconut.typing.Union[EmptyR[_coconut_typevar_S_1, _coconut_typevar_A_2], SnocR[_coconut_typevar_S_1, _coconut_typevar_A_2]]  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    _coconut_union_ViewR.__union_variants__ = (EmptyR, SnocR)  #332 (line in Coconut source)
    _coconut_union_ViewR.__union__ = _coconut_union_ViewR  #332 (line in Coconut source)
    ViewR = _coconut_union_ViewR  #332 (line in Coconut source)

empty: FingerTree[T.Any, T.Any] = FingerTree(_empty)  #347 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #347 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def singleton(x: _coconut_typevar_A_3) -> FingerTree[T.Any, _coconut_typevar_A_3]:  #350 (line in Coconut source)
    """
    singleton :: Measured v a => a -> FingerTree v a
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_Single(x))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #350 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> FingerTree[T.Any, _coconut_typevar_A_4]:  #357 (line in Coconut source)
    """
    fromList :: Measured v a => [a] -> FingerTree v a
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_build(tuple(xs)))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #357 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def cons(x: _coconut_typevar_B_1, t: FingerTree[_coconut_typevar_V_1, _coconut_typevar_A_5]) -> FingerTree[_coconut_typevar_V_1, _coconut.Union[_coconut_typevar_A_5, _coconut_typevar_B_1]]:  #364 (line in Coconut source)
    """
    (<|) :: Measured v a => a -> FingerTree v a -> FingerTree v a
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_cons(x, t.tree))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #364 (line in Coconut source)


_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #371 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #371 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def snoc(t: FingerTree[_coconut_typevar_V_2, _coconut_typevar_A_6], x: _coconut_typevar_B_2) -> FingerTree[_coconut_typevar_V_2, _coconut.Union[_coconut_typevar_A_6, _coconut_typevar_B_2]]:  #371 (line in Coconut source)
    """
    (|>) :: Measured v a => FingerTree v a -> a -> FingerTree v a
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_snoc(t.tree, x))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #371 (line in Coconut source)


_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def append(s: FingerTree[_coconut_typevar_V_3, _coconut_typevar_A_7], t: FingerTree[_coconut_typevar_V_3, _coconut_typevar_B_3]) -> FingerTree[_coconut_typevar_V_3, _coconut.Union[_coconut_typevar_A_7, _coconut_typevar_B_3]]:  #378 (line in Coconut source)
    """
    (><) :: Measured v a => FingerTree v a -> FingerTree v a -> FingerTree v a
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_join(s.tree, (), t.tree))  #382 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #378 (line in Coconut source)


_coconut_op_U3e_U3c = append  #387 (line in Coconut source)


def null(t: FingerTree[T.Any, T.Any]) -> bool:  #390 (line in Coconut source)
    """
    null :: FingerTree v a -> Bool
    """  #393 (line in Coconut source)
    return (_coconut.isinstance)(t.tree, _Empty)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #390 (line in Coconut source)


if TYPE_CHECKING:  #397 (line in Coconut source)
    _coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #397 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #397 (line in Coconut source)
    def viewl(t: FingerTree[_coconut_typevar_V_4, _coconut_typevar_A_8]) -> ViewL[FingerTree[_coconut_typevar_V_4, _coconut_typevar_A_8], _coconut_typevar_A_8]:  #397 (line in Coconut source)
        """
    viewl :: Measured v a => FingerTree v a -> ViewL (FingerTree v) a
    """  #397 (line in Coconut source)

        if _coconut.bool():  #402 (line in Coconut source)
            _coconut_case_t_0 = _coconut_sentinel  #402 (line in Coconut source)
            return EmptyL()  #402 (line in Coconut source)
        _coconut_case_t_1 = _coconut_sentinel  #403 (line in Coconut source)
        _coconut_where_x_0, _coconut_where_rest_3 = _uncons(_coconut_case_t_1.tree)  #404 (line in Coconut source)


        return ConsL(_coconut_where_x_0, FingerTree(_coconut_where_rest_3))  #403 (line in Coconut source)

else:  #397 (line in Coconut source)
    @_coconut_match_params('0 t')  #397 (line in Coconut source)
    def viewl(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #397 (line in Coconut source)
        """
    viewl :: Measured v a => FingerTree v a -> ViewL (FingerTree v) a
    """  #397 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #397 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #397 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #397 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #397 (line in Coconut source)
        if not _coconut_match_check_15:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #402 (line in Coconut source)
                if (null)(_coconut_match_temp_109):  #402 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_109  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_15 = True  #402 (line in Coconut source)
            if _coconut_match_check_15:  #402 (line in Coconut source)
                t = _coconut_match_set_name_t  #402 (line in Coconut source)

                return EmptyL()  #402 (line in Coconut source)

        if not _coconut_match_check_15:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #403 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_110  #403 (line in Coconut source)
                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                    _coconut_match_check_15 = True  #403 (line in Coconut source)
            if _coconut_match_check_15:  #403 (line in Coconut source)
                t = _coconut_match_set_name_t  #403 (line in Coconut source)

                _coconut_where_x_0, _coconut_where_rest_3 = _uncons(t.tree)  #404 (line in Coconut source)


                return ConsL(_coconut_where_x_0, FingerTree(_coconut_where_rest_3))  #403 (line in Coconut source)


        if _coconut_match_check_15 is False:  #397 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def viewl[V, A]', _coconut_match_args, _coconut_match_kwargs)  #397 (line in Coconut source)




if TYPE_CHECKING:  #407 (line in Coconut source)
    _coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #407 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #407 (line in Coconut source)
    def viewr(t: FingerTree[_coconut_typevar_V_5, _coconut_typevar_A_9]) -> ViewR[FingerTree[_coconut_typevar_V_5, _coconut_typevar_A_9], _coconut_typevar_A_9]:  #407 (line in Coconut source)
        """
    viewr :: Measured v a => FingerTree v a -> ViewR (FingerTree v) a
    """  #407 (line in Coconut source)

        if _coconut.bool():  #412 (line in Coconut source)
            _coconut_case_t_2 = _coconut_sentinel  #412 (line in Coconut source)
            return EmptyR()  #412 (line in Coconut source)
        _coconut_case_t_3 = _coconut_sentinel  #413 (line in Coconut source)
        _coconut_where_rest_4, _coconut_where_x_1 = _unsnoc(_coconut_case_t_3.tree)  #414 (line in Coconut source)


        # Searching and splitting:


        return SnocR(FingerTree(_coconut_where_rest_4), _coconut_where_x_1)  #413 (line in Coconut source)

else:  #407 (line in Coconut source)
    @_coconut_match_params('0 t')  #407 (line in Coconut source)
    def viewr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #407 (line in Coconut source)
        """
    viewr :: Measured v a => FingerTree v a -> ViewR (FingerTree v) a
    """  #407 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #407 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #407 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #407 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #407 (line in Coconut source)
        if not _coconut_match_check_16:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #412 (line in Coconut source)
                if (null)(_coconut_match_temp_111):  #412 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_111  #412 (line in Coconut source)
                    if not _coconut_match_kwargs:  #412 (line in Coconut source)
                        _coconut_match_check_16 = True  #412 (line in Coconut source)
            if _coconut_match_check_16:  #412 (line in Coconut source)
                t = _coconut_match_set_name_t  #412 (line in Coconut source)

                return EmptyR()  #412 (line in Coconut source)

        if not _coconut_match_check_16:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #413 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #413 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_112  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_16 = True  #413 (line in Coconut source)
            if _coconut_match_check_16:  #413 (line in Coconut source)
                t = _coconut_match_set_name_t  #413 (line in Coconut source)

                _coconut_where_rest_4, _coconut_where_x_1 = _unsnoc(t.tree)  #414 (line in Coconut source)





                return SnocR(FingerTree(_coconut_where_rest_4), _coconut_where_x_1)  #413 (line in Coconut source)


        if _coconut_match_check_16 is False:  #407 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def viewr[V, A]', _coconut_match_args, _coconut_match_kwargs)  #407 (line in Coconut source)




_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #420 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #420 (line in Coconut source)
class _coconut_union_SearchResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_V_6, _coconut_typevar_A_10]):  #420 (line in Coconut source)
    """
    data SearchResult v a = Position (FingerTree v a) a (FingerTree v a) | OnLeft | OnRight | Nowhere
    -- the element where a predicate becomes true, with what's on each side of
    --  it; or that the predicate is already true at the start, is false even
    --  at the end, or that neither makes any sense (it goes from true to
    --  false)
    """  #427 (line in Coconut source)
    __slots__ = ()  #420 (line in Coconut source)
    if TYPE_CHECKING:  #420 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SearchResult[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #420 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SearchResult[_coconut.typing.Any, _coconut.typing.Any]]]'  #420 (line in Coconut source)
    else:  #420 (line in Coconut source)
        _coconut_union_variants = ('Position', 'OnLeft', 'OnRight', 'Nowhere')  #420 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SearchResult = _coconut.class_named(_coconut_py_str('SearchResult'))(_coconut_union_SearchResult)  #420 (line in Coconut source)
if TYPE_CHECKING:  #428 (line in Coconut source)
    class _coconut_data_fields_Position(_coconut.typing.Tuple['FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]', '_coconut_typevar_A_10', 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_6, _coconut_typevar_A_10]):  #428 (line in Coconut source)
        __match_args__ = ('left', 'x', 'right')  #428 (line in Coconut source)
        def __new__(cls, left: 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]', x: '_coconut_typevar_A_10', right: 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]'):  #428 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def left(self) -> 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_10':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def right(self) -> 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
else:  #428 (line in Coconut source)
    class _coconut_data_fields_Position(_coconut.NamedTuple("Position", [("left", 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]'), ("x", '_coconut_typevar_A_10'), ("right", 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]')]), _coconut.typing.Generic[_coconut_typevar_V_6, _coconut_typevar_A_10]):  #428 (line in Coconut source)
        __slots__ = ()  #428 (line in Coconut source)
class Position(_coconut_union_SearchResult[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut_data_fields_Position[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut.union_variant):  #428 (line in Coconut source)
    __slots__ = ()  #428 (line in Coconut source)
    _coconut_is_data = True  #428 (line in Coconut source)
    __match_args__ = ('left', 'x', 'right')  #428 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #428 (line in Coconut source)
    def __eq__(self, other):  #428 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #428 (line in Coconut source)
    def __hash__(self):  #428 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #428 (line in Coconut source)
    if not TYPE_CHECKING:  #428 (line in Coconut source)
        left: FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]  #428 (line in Coconut source)
        x: _coconut_typevar_A_10  #428 (line in Coconut source)
        right: FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]  #428 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #428 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #428 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #428 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #428 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #428 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #428 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, x, right,) = _coconut.data_field_getters(3)  #428 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #428 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'x', 'right'))  #428 (line in Coconut source)
class OnLeft(_coconut_union_SearchResult[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut.collections.namedtuple("OnLeft", ()), _coconut.union_variant):  #429 (line in Coconut source)
    __slots__ = ()  #429 (line in Coconut source)
    _coconut_is_data = True  #429 (line in Coconut source)
    __match_args__ = ()  #429 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #429 (line in Coconut source)
    def __eq__(self, other):  #429 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #429 (line in Coconut source)
    def __hash__(self):  #429 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #429 (line in Coconut source)
    if not TYPE_CHECKING:  #429 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #429 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #429 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #429 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #429 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #429 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #429 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #429 (line in Coconut source)

class OnRight(_coconut_union_SearchResult[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut.collections.namedtuple("OnRight", ()), _coconut.union_variant):  #430 (line in Coconut source)
    __slots__ = ()  #430 (line in Coconut source)
    _coconut_is_data = True  #430 (line in Coconut source)
    __match_args__ = ()  #430 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #430 (line in Coconut source)
    def __eq__(self, other):  #430 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #430 (line in Coconut source)
    def __hash__(self):  #430 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #430 (line in Coconut source)
    if not TYPE_CHECKING:  #430 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #430 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #430 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #430 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #430 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #430 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #430 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #430 (line in Coconut source)

class Nowhere(_coconut_union_SearchResult[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut.collections.namedtuple("Nowhere", ()), _coconut.union_variant):  #431 (line in Coconut source)
    __slots__ = ()  #431 (line in Coconut source)
    _coconut_is_data = True  #431 (line in Coconut source)
    __match_args__ = ()  #431 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #431 (line in Coconut source)
    def __eq__(self, other):  #431 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #431 (line in Coconut source)
    def __hash__(self):  #431 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #431 (line in Coconut source)
    if not TYPE_CHECKING:  #431 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #431 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #431 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #431 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #431 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #431 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #431 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #431 (line in Coconut source)



if TYPE_CHECKING:  #420 (line in Coconut source)
    SearchResult: _coconut.typing.TypeAlias = _coconut.typing.Union[Position[_coconut_typevar_V_6, _coconut_typevar_A_10], OnLeft[_coconut_typevar_V_6, _coconut_typevar_A_10], OnRight[_coconut_typevar_V_6, _coconut_typevar_A_10], Nowhere[_coconut_typevar_V_6, _coconut_typevar_A_10]]  #420 (line in Coconut source)
else:  #420 (line in Coconut source)
    _coconut_union_SearchResult.__union_variants__ = (Position, OnLeft, OnRight, Nowhere)  #420 (line in Coconut source)
    _coconut_union_SearchResult.__union__ = _coconut_union_SearchResult  #420 (line in Coconut source)
    SearchResult = _coconut_union_SearchResult  #420 (line in Coconut source)

@_coconut_tco  #434 (line in Coconut source)
def _nothing_measured(t: FingerTree[T.Any, T.Any]) -> T.Any:  #434 (line in Coconut source)
    """mempty, of the type of t's measure."""  #435 (line in Coconut source)
    if t:  #436 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(mempty, measure(t))  #436 (line in Coconut source)
    return mempty  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_measured)  #434 (line in Coconut source)


_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #439 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #439 (line in Coconut source)

def search(p: _coconut.typing.Callable[[_coconut_typevar_V_7, _coconut_typevar_V_7], bool], t: FingerTree[_coconut_typevar_V_7, _coconut_typevar_A_11]) -> SearchResult[_coconut_typevar_V_7, _coconut_typevar_A_11]:  #439 (line in Coconut source)
    """
    search :: Measured v a => (v -> v -> Bool) -> FingerTree v a -> SearchResult v a
    -- p(before, after) gets the measures of the elements on each side of a
    --  point, and should go from false to true somewhere
    """  #444 (line in Coconut source)
    none, total = _nothing_measured(t), measure(t)  #445 (line in Coconut source)
    _coconut_case_match_to_0 = (p(none, total), p(total, none))  #446 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #447 (line in Coconut source)
    if not TYPE_CHECKING:  #447 (line in Coconut source)
        _coconut_case_fact_3 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #447 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #447 (line in Coconut source)
        if TYPE_CHECKING:  #447 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #447 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #447 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is True):  #447 (line in Coconut source)
            _coconut_case_match_check_0 = True  #447 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #447 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #447 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #447 (line in Coconut source)
        return OnLeft()  #448 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #449 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #449 (line in Coconut source)
            if TYPE_CHECKING:  #449 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #449 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #449 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is False):  #449 (line in Coconut source)
                _coconut_case_match_check_0 = True  #449 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #449 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #449 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #449 (line in Coconut source)
            return OnRight()  #450 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #451 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #451 (line in Coconut source)
            if TYPE_CHECKING:  #451 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #451 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #451 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is False):  #451 (line in Coconut source)
                _coconut_case_match_check_0 = True  #451 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #451 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #451 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #451 (line in Coconut source)
            return Nowhere()  #452 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #453 (line in Coconut source)
        left, x, right = _search_tree(  #454 (line in Coconut source)
            lambda before, after: p(before, after()), none, t.tree, lambda: none)  #455 (line in Coconut source)
        return Position(FingerTree(left), x, FingerTree(right))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #439 (line in Coconut source)


_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #460 (line in Coconut source)

def split(  #460 (line in Coconut source)
    p: _coconut.typing.Callable[[_coconut_typevar_V_8], bool],  #461 (line in Coconut source)
    t: FingerTree[_coconut_typevar_V_8, _coconut_typevar_A_12]) -> (  #462 (line in Coconut source)
    _coconut.typing.Tuple[FingerTree[_coconut_typevar_V_8, _coconut_typevar_A_12], FingerTree[_coconut_typevar_V_8, _coconut_typevar_A_12]]):  #463 (line in Coconut source)
    """
    split :: Measured v a => (v -> Bool) -> FingerTree v a -> (FingerTree v a, FingerTree v a)
    -- p gets the measure of everything up to some element, and should go
    --  from false to true, at the first element of the second part
    """  #468 (line in Coconut source)
    if null(t) or not p(measure(t)):  #469 (line in Coconut source)
        return (t, empty)  #470 (line in Coconut source)
    left, x, right = _search_tree(lambda before, _: p(before), mempty, t.tree, lambda: mempty)  #471 (line in Coconut source)
    return (FingerTree(left), FingerTree(_cons(x, right)))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #460 (line in Coconut source)


_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #475 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #475 (line in Coconut source)

def takeUntil(p: _coconut.typing.Callable[[_coconut_typevar_V_9], bool], t: FingerTree[_coconut_typevar_V_9, _coconut_typevar_A_13]) -> FingerTree[_coconut_typevar_V_9, _coconut_typevar_A_13]:  #475 (line in Coconut source)
    """
    takeUntil :: Measured v a => (v -> Bool) -> FingerTree v a -> FingerTree v a
    -- the longest prefix whose measure doesn't satisfy p
    """  #479 (line in Coconut source)
    return split(p, t)[0]  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeUntil)  #475 (line in Coconut source)


_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #483 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #483 (line in Coconut source)

def dropUntil(p: _coconut.typing.Callable[[_coconut_typevar_V_10], bool], t: FingerTree[_coconut_typevar_V_10, _coconut_typevar_A_14]) -> FingerTree[_coconut_typevar_V_10, _coconut_typevar_A_14]:  #483 (line in Coconut source)
    """
    dropUntil :: Measured v a => (v -> Bool) -> FingerTree v a -> FingerTree v a
    -- what's left after the longest prefix whose measure doesn't satisfy p
    """  #487 (line in Coconut source)
    return split(p, t)[1]  #488 (line in Coconut source)


# Transforming:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropUntil)  #483 (line in Coconut source)


_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #494 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #494 (line in Coconut source)

@_coconut_tco  #497 (line in Coconut source)
def reverse(t: FingerTree[_coconut_typevar_V_11, _coconut_typevar_A_15]) -> FingerTree[_coconut_typevar_V_11, _coconut_typevar_A_15]:  #494 (line in Coconut source)
    """
    reverse :: Measured v a => FingerTree v a -> FingerTree v a
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(reversed([*t,]))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #494 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #501 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #501 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def fmap_(func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_B_4], t: FingerTree[T.Any, _coconut_typevar_A_16]) -> FingerTree[T.Any, _coconut_typevar_B_4]:  #501 (line in Coconut source)
    """
    fmap' :: (Measured v1 a1, Measured v2 a2) => (a1 -> a2) -> FingerTree v1 a1 -> FingerTree v2 a2
    -- like fmap, but the new elements need to have measures too (so a
    --  FingerTree isn't a Functor)
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(map(func, t))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmap_)  #501 (line in Coconut source)


_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #510 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #510 (line in Coconut source)

def _with_pos(t: FingerTree[_coconut_typevar_V_12, _coconut_typevar_A_17]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_V_12, _coconut_typevar_A_17])]:  #510 (line in Coconut source)
    """Each element, after the measure of what comes before it."""  #511 (line in Coconut source)
    return zip(scan(mappend, map(measure, t), _nothing_measured(t)), t)  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_pos)  #510 (line in Coconut source)


_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #515 (line in Coconut source)
_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #515 (line in Coconut source)

def _with_context(t: FingerTree[_coconut_typevar_V_13, _coconut_typevar_A_18]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_V_13, _coconut_typevar_A_18, _coconut_typevar_V_13])]:  #515 (line in Coconut source)
    """Each element, between the measures of what comes before it and after it."""  #516 (line in Coconut source)
    _coconut_where_measures_0 = [*map(measure, t),]  #518 (line in Coconut source)
    _coconut_where_afters_0 = [*scan(flip(mappend), reversed(_coconut_where_measures_0), _nothing_measured(t)),][::-1]  #519 (line in Coconut source)


    return ((before, x, after) for (before, x), after in zip(_with_pos(t), _coconut_where_afters_0[1:]))  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_context)  #515 (line in Coconut source)


_coconut_typevar_V_14 = _coconut.typing.TypeVar("_coconut_typevar_V_14", infer_variance=True)  #522 (line in Coconut source)
_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #522 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #522 (line in Coconut source)

@_coconut_tco  #529 (line in Coconut source)
def fmapWithPos(  #522 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_V_14, _coconut_typevar_A_19], _coconut_typevar_B_5],  #523 (line in Coconut source)
    t: FingerTree[_coconut_typevar_V_14, _coconut_typevar_A_19]  #524 (line in Coconut source)
    ) -> FingerTree[T.Any, _coconut_typevar_B_5]:  #525 (line in Coconut source)
    """
    fmapWithPos :: (Measured v1 a1, Measured v2 a2) => (v1 -> a1 -> a2) -> FingerTree v1 a1 -> FingerTree v2 a2
    -- func also gets the measure of everything before the element
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(  #530 (line in Coconut source)
        (starmap)(func,  #533 (line in Coconut source)
        (_with_pos)(t)))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapWithPos)  #522 (line in Coconut source)


_coconut_typevar_V_15 = _coconut.typing.TypeVar("_coconut_typevar_V_15", infer_variance=True)  #538 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #538 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #538 (line in Coconut source)

@_coconut_tco  #545 (line in Coconut source)
def fmapWithContext(  #538 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_V_15, _coconut_typevar_A_20, _coconut_typevar_V_15], _coconut_typevar_B_6],  #539 (line in Coconut source)
    t: FingerTree[_coconut_typevar_V_15, _coconut_typevar_A_20]  #540 (line in Coconut source)
    ) -> FingerTree[T.Any, _coconut_typevar_B_6]:  #541 (line in Coconut source)
    """
    fmapWithContext :: (Measured v1 a1, Measured v2 a2) => (v1 -> a1 -> v1 -> a2) -> FingerTree v1 a1 -> FingerTree v2 a2
    -- func also gets the measures of everything before and after the element
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(  #546 (line in Coconut source)
        (starmap)(func,  #549 (line in Coconut source)
        (_with_context)(t)))  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapWithContext)  #538 (line in Coconut source)


_coconut_typevar_V_16 = _coconut.typing.TypeVar("_coconut_typevar_V_16", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #554 (line in Coconut source)

@_coconut_tco  #558 (line in Coconut source)
def unsafeFmap(func: _coconut.typing.Callable[[_coconut_typevar_A_21], _coconut_typevar_B_7], t: FingerTree[_coconut_typevar_V_16, _coconut_typevar_A_21]) -> FingerTree[_coconut_typevar_V_16, _coconut_typevar_B_7]:  #554 (line in Coconut source)
    """
    unsafeFmap :: (a -> b) -> FingerTree v a -> FingerTree v b
    -- like fmap_, for a function that doesn't change the measures
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_map_tree(func, t.tree))  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFmap)  #554 (line in Coconut source)


_coconut_typevar_V_17 = _coconut.typing.TypeVar("_coconut_typevar_V_17", infer_variance=True)  #562 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #562 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #562 (line in Coconut source)

def foldlWithPos(func: _coconut.typing.Callable[[_coconut_typevar_B_8, _coconut_typevar_V_17, _coconut_typevar_A_22], _coconut_typevar_B_8], z: _coconut_typevar_B_8, t: FingerTree[_coconut_typevar_V_17, _coconut_typevar_A_22]) -> _coconut_typevar_B_8:  #562 (line in Coconut source)
    """
    foldlWithPos :: Measured v a => (b -> v -> a -> b) -> b -> FingerTree v a -> b
    """  #565 (line in Coconut source)
    return reduce(lambda acc, item: func(acc, *item), _with_pos(t), z)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithPos)  #562 (line in Coconut source)


_coconut_typevar_V_18 = _coconut.typing.TypeVar("_coconut_typevar_V_18", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #569 (line in Coconut source)

@_coconut_tco  #572 (line in Coconut source)
def foldrWithPos(func: _coconut.typing.Callable[[_coconut_typevar_V_18, _coconut_typevar_A_23, _coconut_typevar_B_9], _coconut_typevar_B_9], z: _coconut_typevar_B_9, t: FingerTree[_coconut_typevar_V_18, _coconut_typevar_A_23]) -> _coconut_typevar_B_9:  #569 (line in Coconut source)
    """
    foldrWithPos :: Measured v a => (v -> a -> b -> b) -> b -> FingerTree v a -> b
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda item, acc: func(*item, acc), z, [*_with_pos(t),])  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithPos)  #569 (line in Coconut source)


_coconut_typevar_V_19 = _coconut.typing.TypeVar("_coconut_typevar_V_19", infer_variance=True)  #576 (line in Coconut source)
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #576 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #576 (line in Coconut source)

def foldlWithContext(func: _coconut.typing.Callable[[_coconut_typevar_B_10, _coconut_typevar_V_19, _coconut_typevar_A_24, _coconut_typevar_V_19], _coconut_typevar_B_10], z: _coconut_typevar_B_10, t: FingerTree[_coconut_typevar_V_19, _coconut_typevar_A_24]) -> _coconut_typevar_B_10:  #576 (line in Coconut source)
    """
    foldlWithContext :: Measured v a => (b -> v -> a -> v -> b) -> b -> FingerTree v a -> b
    """  #579 (line in Coconut source)
    return reduce(lambda acc, item: func(acc, *item), _with_context(t), z)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithContext)  #576 (line in Coconut source)


_coconut_typevar_V_20 = _coconut.typing.TypeVar("_coconut_typevar_V_20", infer_variance=True)  #583 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #583 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #583 (line in Coconut source)

@_coconut_tco  #586 (line in Coconut source)
def foldrWithContext(func: _coconut.typing.Callable[[_coconut_typevar_V_20, _coconut_typevar_A_25, _coconut_typevar_V_20, _coconut_typevar_B_11], _coconut_typevar_B_11], z: _coconut_typevar_B_11, t: FingerTree[_coconut_typevar_V_20, _coconut_typevar_A_25]) -> _coconut_typevar_B_11:  #583 (line in Coconut source)
    """
    foldrWithContext :: Measured v a => (v -> a -> v -> b -> b) -> b -> FingerTree v a -> b
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda item, acc: func(*item, acc), z, [*_with_context(t),])  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithContext)  #583 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def traverse_(func: _coconut.typing.Callable[[T.Any], T.Any], t: FingerTree[T.Any, T.Any]) -> T.Any:  #590 (line in Coconut source)
    """
    traverse' :: (Measured v1 a1, Measured v2 a2, Applicative f) => (a1 -> f a2) -> FingerTree v1 a1 -> f (FingerTree v2 a2)
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, traverse(func, toList(t)))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #590 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def traverseWithPos(  #597 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #598 (line in Coconut source)
    t: FingerTree[T.Any, T.Any]  #599 (line in Coconut source)
    ) -> T.Any:  #600 (line in Coconut source)
    """
    traverseWithPos :: (Measured v1 a1, Measured v2 a2, Applicative f) => (v1 -> a1 -> f a2) -> FingerTree v1 a1 -> f (FingerTree v2 a2)
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, traverse(lambda item: func(*item), [*_with_pos(t),]))  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithPos)  #597 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def traverseWithContext(  #607 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #608 (line in Coconut source)
    t: FingerTree[T.Any, T.Any]  #609 (line in Coconut source)
    ) -> T.Any:  #610 (line in Coconut source)
    """
    traverseWithContext :: (Measured v1 a1, Measured v2 a2, Applicative f) => (v1 -> a1 -> v1 -> f a2) -> FingerTree v1 a1 -> f (FingerTree v2 a2)
    """  #613 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, traverse(lambda item: func(*item), [*_with_context(t),]))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithContext)  #607 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def unsafeTraverse(func: _coconut.typing.Callable[[T.Any], T.Any], t: FingerTree[T.Any, T.Any]) -> T.Any:  #617 (line in Coconut source)
    """
    unsafeTraverse :: Applicative f => (a -> f b) -> FingerTree v a -> f (FingerTree v b)
    -- like traverse_, for a function that doesn't change the measures
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #622 (line in Coconut source)
        lambda ys:  #623 (line in Coconut source)
            ((lambda new: unsafeFmap(lambda _: next(new), t)))(  #624 (line in Coconut source)
        iter(ys)),  #623 (line in Coconut source)
        traverse(func, toList(t)))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeTraverse)  #617 (line in Coconut source)


__all__ = [  #630 (line in Coconut source)
    "viewl",  #631 (line in Coconut source)
    "split",  #632 (line in Coconut source)
    "measure",  #633 (line in Coconut source)
    "FingerTree",  #634 (line in Coconut source)
    "ViewL",  #635 (line in Coconut source)
    "EmptyL",  #636 (line in Coconut source)
    "ConsL",  #637 (line in Coconut source)
    "ViewR",  #638 (line in Coconut source)
    "EmptyR",  #639 (line in Coconut source)
    "SnocR",  #640 (line in Coconut source)
    "empty",  #641 (line in Coconut source)
    "singleton",  #642 (line in Coconut source)
    "fromList",  #643 (line in Coconut source)
    "cons",  #644 (line in Coconut source)
    "snoc",  #645 (line in Coconut source)
    "append", "_coconut_op_U3e_U3c",  #646 (line in Coconut source)
    "null",  #648 (line in Coconut source)
    "viewr",  #649 (line in Coconut source)
    "SearchResult",  #650 (line in Coconut source)
    "Position",  #651 (line in Coconut source)
    "OnLeft",  #652 (line in Coconut source)
    "OnRight",  #653 (line in Coconut source)
    "Nowhere",  #654 (line in Coconut source)
    "search",  #655 (line in Coconut source)
    "takeUntil",  #656 (line in Coconut source)
    "dropUntil",  #657 (line in Coconut source)
    "reverse",  #658 (line in Coconut source)
    "fmap_",  #659 (line in Coconut source)
    "fmapWithPos",  #660 (line in Coconut source)
    "fmapWithContext",  #661 (line in Coconut source)
    "unsafeFmap",  #662 (line in Coconut source)
    "foldlWithPos",  #663 (line in Coconut source)
    "foldrWithPos",  #664 (line in Coconut source)
    "foldlWithContext",  #665 (line in Coconut source)
    "foldrWithContext",  #666 (line in Coconut source)
    "traverse_",  #667 (line in Coconut source)
    "traverseWithPos",  #668 (line in Coconut source)
    "traverseWithContext",  #669 (line in Coconut source)
    "unsafeTraverse"]  #670 (line in Coconut source)
