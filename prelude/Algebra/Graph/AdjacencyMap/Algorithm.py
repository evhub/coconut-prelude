#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac231e70

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Algebra/Graph/AdjacencyMap/Algorithm.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.AdjacencyMap.Algorithm (from the algebraic-graphs package):
searches of a graph, and orders of its vertices.

    topSort(edges([(1, 2), (3, 1)])) == Right([3, 1, 2])
    topSort(edges([(1, 2), (2, 1)])) == Left(NonEmpty(2, [1]))

Vertices are visited in order, so the results don't depend on how a graph
was made. None of these use the stack, however long a graph's paths are.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import AdjacencyMap  #15 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import gmap  #15 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasEdge  #15 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasVertex  #15 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import postSet  #15 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import transpose  #15 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexList  #15 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexSet  #15 (line in Coconut source)
from prelude.Algebra.Graph.NonEmpty.AdjacencyMap import AdjacencyMap as _NonEmptyMap  #18 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #19 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList as _nonempty  #20 (line in Coconut source)
from prelude.Data.Tree import Node  #21 (line in Coconut source)


#: type Cycle = NonEmpty
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    Cycle = _coconut.TypeAliasType("Cycle", 'NonEmpty[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Cycle = _coconut_type_alias('Cycle', 'NonEmpty[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #25 (line in Coconut source)



class _coconut_union__Step(_coconut.union_base):  #28 (line in Coconut source)
    """What a depth-first search does next."""  #29 (line in Coconut source)
# visits a vertex for the first time
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Enter], _coconut.typing.Type[_Exit], _coconut.typing.Type[_Again]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Step]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('_Enter', '_Exit', '_Again')  #28 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Step'))(_coconut_union__Step)  #28 (line in Coconut source)
class _Enter(_coconut_union__Step, _coconut.typing.NamedTuple("_Enter", [("x", 'T.Any')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('x',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        x: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #31 (line in Coconut source)
# has visited everything next to it
class _Exit(_coconut_union__Step, _coconut.typing.NamedTuple("_Exit", [("x", 'T.Any')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('x',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        x: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #33 (line in Coconut source)
# finds an edge to a vertex that it's visited already
class _Again(_coconut_union__Step, _coconut.typing.NamedTuple("_Again", [("x", 'T.Any')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('x',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        x: T.Any  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #35 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    _Step = _Enter | _Exit | _Again  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union__Step.__union_variants__ = (_Enter, _Exit, _Again)  #28 (line in Coconut source)
    _coconut_union__Step.__union__ = _coconut_union__Step  #28 (line in Coconut source)
    _Step = _coconut_union__Step  #28 (line in Coconut source)

def _is_new(seen: T.Set[T.Any], x: T.Any) -> bool:  #38 (line in Coconut source)
    before = len(seen)  #39 (line in Coconut source)
    seen.add(x)  # NOQA (it only lasts for one search)  #40 (line in Coconut source)
    return len(seen) > before  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_new)  #38 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _search(next_to: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], roots: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[_Step]:  #44 (line in Coconut source)
    """The steps of a depth-first search."""  #45 (line in Coconut source)
    seen: T.Set[T.Any] = set()  #46 (line in Coconut source)

    def step(stack: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Step, T.Any])]:  #48 (line in Coconut source)
        if not stack:  #49 (line in Coconut source)
            return None  #50 (line in Coconut source)
        todo, rest = stack  #51 (line in Coconut source)
        if (isinstance)(todo, _Exit):  #52 (line in Coconut source)
            return (todo, rest)  #53 (line in Coconut source)
        if not _is_new(seen, todo.x):  #54 (line in Coconut source)
            return (_Again(todo.x), rest)  #55 (line in Coconut source)
        return (todo, pushed(next_to(todo.x), (_Exit(todo.x), rest)))  #56 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "_Step": lambda: _Step})  #48 (line in Coconut source)


    def pushed(xs: _coconut.typing.Iterable[T.Any], stack: T.Any) -> T.Any:  #58 (line in Coconut source)
        return reduce(  #58 (line in Coconut source)
            lambda below, x: (_Enter(x), below), reversed(list(xs)), stack)  #59 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushed, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #58 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(step, pushed(roots, ()))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search)  #44 (line in Coconut source)


def _next_to(g: AdjacencyMap[T.Any]) -> (_coconut.typing.Callable[[T.Any], T.List[T.Any]]):  #65 (line in Coconut source)
    return lambda x: sorted(postSet(x, g))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_to)  #65 (line in Coconut source)


def _in(g: AdjacencyMap[T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #68 (line in Coconut source)
    return [x for x in xs if hasVertex(x, g)]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in)  #68 (line in Coconut source)


def _grown(forest_: T.Any, step: _Step) -> T.Any:  #71 (line in Coconut source)
    """Adds a step to a stack of the trees so far at each depth, the last of them first."""  #72 (line in Coconut source)
    _coconut_case_match_to_0 = step  #73 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #74 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _Enter):  #74 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Enter and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Enter, '_Enter', 1)  #74 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #74 (line in Coconut source)
            _coconut_case_match_check_0 = True  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
        return ((), forest_)  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
            x = _coconut_sentinel  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Exit):  #76 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Exit and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Exit, '_Exit', 1)  #76 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0:  #76 (line in Coconut source)
            x = _coconut_match_set_name_x  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            below, (siblings, rest) = forest_  #77 (line in Coconut source)
            return ((Node(x, _unlinked(below)), siblings), rest)  #78 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Again):  #79 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Again and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Again, '_Again', 1)  #79 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #79 (line in Coconut source)
                _coconut_case_match_check_0 = True  #79 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
            return forest_  #80 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Enter) or _coconut.isinstance(_coconut_case_match_to_0, _Exit) or _coconut.isinstance(_coconut_case_match_to_0, _Again):  #73 (line in Coconut source)
                _coconut.match_already_handled()  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #73 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #73 (line in Coconut source)
            try: assert not _coconut.isinstance(step, (_Enter, _Exit, _Again))  #73 (line in Coconut source)
            finally: pass  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grown)  #71 (line in Coconut source)


def _unlinked(linked: T.Any) -> T.List[T.Any]:  #83 (line in Coconut source)
    return list(unfold(lambda rest: rest or None, linked))[::-1]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #83 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def bfsForest(g: AdjacencyMap[_coconut_typevar_A_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> T.List[Node[_coconut_typevar_A_1]]:  #87 (line in Coconut source)
    """bfsForest :: Ord a => AdjacencyMap a -> [a] -> Forest a -- of what's reached, by the shortest ways there"""  #88 (line in Coconut source)
    return _coconut_tail_call_of(_planted)(_levels(g, xs))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfsForest)  #87 (line in Coconut source)


def _planted(levels: T.List[T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]]) -> T.List[Node[T.Any]]:  #92 (line in Coconut source)
    below = reduce(  #93 (line in Coconut source)
        lambda trees, level: {x: Node(x, [trees[y] for y in ys]) for x, ys in level}, reversed(levels), {})  #94 (line in Coconut source)
    return list(below.values())  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_planted)  #92 (line in Coconut source)


def _levels(g: AdjacencyMap[T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]]:  #99 (line in Coconut source)
    """The vertices at each distance, with those that are found from each."""  #100 (line in Coconut source)
    seen: T.Set[T.Any] = set()  #101 (line in Coconut source)
    next_to = _next_to(g)  #102 (line in Coconut source)

    def found(ys: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #104 (line in Coconut source)
        return [y for y in ys if _is_new(seen, y)]  #104 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #104 (line in Coconut source)


    def spread(ys: _coconut.typing.Iterable[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #106 (line in Coconut source)
        return [(y, found(next_to(y))) for y in ys]  #106 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(spread, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #106 (line in Coconut source)


    return list(takewhile(bool, iterate(lambda level: spread(flatten((ys for _, ys in level))), spread(found(_in(g, xs))))))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_levels)  #99 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #111 (line in Coconut source)

def bfs(g: AdjacencyMap[_coconut_typevar_A_2], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> T.List[T.List[_coconut_typevar_A_2]]:  #111 (line in Coconut source)
    """bfs :: Ord a => AdjacencyMap a -> [a] -> [[a]] -- what's at each distance from these vertices"""  #112 (line in Coconut source)
    return [[x for x, _ in level] for level in _levels(g, xs)]  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfs)  #111 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def dfsForest(g: AdjacencyMap[_coconut_typevar_A_3]) -> T.List[Node[_coconut_typevar_A_3]]:  #116 (line in Coconut source)
    """dfsForest :: Ord a => AdjacencyMap a -> Forest a"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(dfsForestFrom)(g, vertexList(g))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfsForest)  #116 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def dfsForestFrom(g: AdjacencyMap[_coconut_typevar_A_4], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.List[Node[_coconut_typevar_A_4]]:  #121 (line in Coconut source)
    """dfsForestFrom :: Ord a => AdjacencyMap a -> [a] -> Forest a"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_unlinked)(reduce(_grown, _search(_next_to(g), _in(g, xs)), ((), ()))[0])  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfsForestFrom)  #121 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #126 (line in Coconut source)

def dfs(g: AdjacencyMap[_coconut_typevar_A_5], xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> T.List[_coconut_typevar_A_5]:  #126 (line in Coconut source)
    """dfs :: Ord a => AdjacencyMap a -> [a] -> [a] -- what can be reached from these vertices"""  #127 (line in Coconut source)
    return [step.x for step in _search(_next_to(g), _in(g, xs)) if (isinstance)(step, _Enter)]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #126 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def reachable(g: AdjacencyMap[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> T.List[_coconut_typevar_A_6]:  #131 (line in Coconut source)
    """reachable :: Ord a => AdjacencyMap a -> a -> [a]"""  #132 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, [x,])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #131 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def topSort(g: AdjacencyMap[_coconut_typevar_A_7]) -> Either[NonEmpty[_coconut_typevar_A_7], T.List[_coconut_typevar_A_7]]:  #136 (line in Coconut source)
    """
    topSort :: Ord a => AdjacencyMap a -> Either (Cycle a) [a]
    -- the vertices, each before those that it has edges to, and the smallest
    --  first of all such orders; or, if there's no such order, a cycle
    """  #141 (line in Coconut source)
    steps = list(_search(lambda x: reversed(_next_to(g)(x)), reversed(vertexList(g))))  #142 (line in Coconut source)
    left_at = {step.x: i for i, step in enumerate(steps) if (isinstance)(step, _Exit)}  #143 (line in Coconut source)
# an edge to a vertex that hasn't been left yet goes back to it
    back = next((i for i, step in enumerate(steps) if (isinstance)(step, _Again) and left_at[step.x] > i), None)  #145 (line in Coconut source)
    if back is None:  #146 (line in Coconut source)
        return _coconut_tail_call_of(Right)(list(left_at)[::-1])  #147 (line in Coconut source)
    way = [step.x for step in _coconut_iter_getitem(steps, _coconut.slice(None, back)) if (isinstance)(step, _Enter) and left_at[step.x] > back]  #148 (line in Coconut source)
    return _coconut_tail_call_of(Left)(_nonempty(_coconut_iter_getitem(way, _coconut.slice(way.index(steps[back].x), None))))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #136 (line in Coconut source)


def isAcyclic(g: AdjacencyMap[T.Any]) -> bool:  #152 (line in Coconut source)
    """isAcyclic :: Ord a => AdjacencyMap a -> Bool"""  #153 (line in Coconut source)
    return (isinstance)(topSort(g), Right)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAcyclic)  #152 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def scc(g: AdjacencyMap[_coconut_typevar_A_8]) -> AdjacencyMap[_NonEmptyMap[_coconut_typevar_A_8]]:  #157 (line in Coconut source)
    """
    scc :: Ord a => AdjacencyMap a -> AdjacencyMap (NonEmpty.AdjacencyMap a)
    -- the graph of its strongly connected components, each the graph of the
    --  vertices that can reach each other
    """  #162 (line in Coconut source)
# (Kosaraju's algorithm)
    left = [step.x for step in _search(_next_to(g), vertexList(g)) if (isinstance)(step, _Exit)]  #164 (line in Coconut source)
    components = [_coconut.frozenset([*_tree_values(t)]) for t in dfsForestFrom(transpose(g), reversed(left))]  #165 (line in Coconut source)
    index = {x: i for i, xs in enumerate(components) for x in xs}  #166 (line in Coconut source)
    graphs = [_NonEmptyMap(frozendict({x: g.adjacencyMap[x] & xs for x in xs})) for xs in components]  #167 (line in Coconut source)
    joined = gmap(_coconut_partial(_coconut.operator.getitem, index), g).adjacencyMap  #168 (line in Coconut source)
    return _coconut_tail_call_of(gmap)(_coconut_partial(_coconut.operator.getitem, graphs), AdjacencyMap(frozendict({i: js - _coconut.frozenset([i]) for i, js in joined.items()})))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #157 (line in Coconut source)


def _tree_values(t: Node[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #172 (line in Coconut source)
    return (map)(  #173 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.rootLabel) if TYPE_CHECKING else _coconut.operator.attrgetter("rootLabel")),  #174 (line in Coconut source)
        flatten(takewhile(bool, iterate(lambda level: [below for above in level for below in above.subForest], [t,]))))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree_values)  #172 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #178 (line in Coconut source)

def isDfsForestOf(trees: T.List[Node[_coconut_typevar_A_9]], g: AdjacencyMap[_coconut_typevar_A_9]) -> bool:  #178 (line in Coconut source)
    """
    isDfsForestOf :: Ord a => Forest a -> AdjacencyMap a -> Bool
    -- whether some depth-first search of the graph would give this forest
    """  #182 (line in Coconut source)

    def step(stack: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[bool, Node[_coconut_typevar_A_9]]), T.Any])]:  #184 (line in Coconut source)
        if not stack:  #185 (line in Coconut source)
            return None  #186 (line in Coconut source)
        (entering, t), rest = stack  #187 (line in Coconut source)
        return (  #188 (line in Coconut source)
            stack[0],  #189 (line in Coconut source)
            reduce(  #190 (line in Coconut source)
                lambda below, sub: ((True, sub), below), reversed(t.subForest), ((False, t), rest)  #191 (line in Coconut source)
            ) if entering else rest)  #192 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "bool": lambda: bool, "Node": lambda: Node, "_coconut_typevar_A_9": lambda: _coconut_typevar_A_9})  #184 (line in Coconut source)


    steps = list(unfold(step, reduce(lambda below, t: ((True, t), below), reversed(trees), ())))  #195 (line in Coconut source)
    entered = [t.rootLabel for entering, t in steps if entering]  #196 (line in Coconut source)
    when_entered = {t.rootLabel: i for i, (entering, t) in enumerate(steps) if entering}  #197 (line in Coconut source)
    return len(when_entered) == len(entered) and _coconut.frozenset([*entered]) == vertexSet(g) and all(  #198 (line in Coconut source)
        (all((hasEdge(t.rootLabel, sub.rootLabel, g) for sub in t.subForest))  #199 (line in Coconut source)
        and all((when_entered[y] < i for y in postSet(t.rootLabel, g)))  #200 (line in Coconut source)
        for i, (entering, t) in enumerate(steps) if not entering))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDfsForestOf)  #178 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #205 (line in Coconut source)

def isTopSortOf(xs: _coconut.typing.Sequence[_coconut_typevar_A_10], g: AdjacencyMap[_coconut_typevar_A_10]) -> bool:  #205 (line in Coconut source)
    """isTopSortOf :: Ord a => [a] -> AdjacencyMap a -> Bool"""  #206 (line in Coconut source)
    last = {x: i for i, x in enumerate(xs)}  #207 (line in Coconut source)
    first = {x: i for i, x in reversed(list(enumerate(xs)))}  #208 (line in Coconut source)
    return _coconut.frozenset([*xs]) == vertexSet(g) and all((last[x] < first[y] for x, ys in g.adjacencyMap.items() for y in ys))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTopSortOf)  #205 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "bfsForest",  #213 (line in Coconut source)
    "bfs",  #214 (line in Coconut source)
    "dfsForest",  #215 (line in Coconut source)
    "dfsForestFrom",  #216 (line in Coconut source)
    "dfs",  #217 (line in Coconut source)
    "reachable",  #218 (line in Coconut source)
    "topSort",  #219 (line in Coconut source)
    "isAcyclic",  #220 (line in Coconut source)
    "scc",  #221 (line in Coconut source)
    "isDfsForestOf",  #222 (line in Coconut source)
    "isTopSortOf",  #223 (line in Coconut source)
    "Cycle"]  #224 (line in Coconut source)
