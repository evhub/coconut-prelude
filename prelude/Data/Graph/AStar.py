#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43e2325a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Graph/AStar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.AStar (the astar package): the shortest path through a graph, looking
first where a guess says that the goal is nearest.

    def plane(((x, y))) = {(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)}
    def distance((x, y), (u, v)) = abs(x - u) + abs(y - v)

    aStar(plane, distance, distance$((3, 4)), (. == (3, 4)), (0, 0))
    # Just([(0, 1), (0, 2), ...]), whose last is (3, 4)

A graph is a function from a vertex to its neighbors, which don't have to be
finite altogether. Vertices need to be hashable, and ordered.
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

from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Control.Monad import foldM  #19 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #20 (line in Coconut source)
from prelude.Data.Heap import Entry  #21 (line in Coconut source)
from prelude.Data.Heap import Heap  #21 (line in Coconut source)
from prelude.Data.Heap import insert  #21 (line in Coconut source)
from prelude.Data.Heap import singleton as _just_one  #21 (line in Coconut source)
from prelude.Data.Heap import uncons  #21 (line in Coconut source)
import prelude.Data.OrdPSQ as PSQ  #22 (line in Coconut source)


# A path is a cons list, whose last vertex is first.
if TYPE_CHECKING:  #26 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Path])]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Path])]', _coconut.globals())  #26 (line in Coconut source)



class _Search(_coconut.NamedTuple("_Search", [("waiting", 'Heap[T.Any]'), ("best", 'PSQ.OrdPSQ')])):  #29 (line in Coconut source)
    """
    The ends of paths that haven't been continued, as entries with their
    lengths, vertices, and paths, by how long the whole path is guessed to be;
    and for each vertex, how long the shortest path to it so far is, and the
    guess for the rest.
    """  #35 (line in Coconut source)


    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('waiting', 'best')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        waiting: Heap[T.Any]  #29 (line in Coconut source)
        best: PSQ.OrdPSQ  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (waiting, best,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('waiting', 'best'))  #29 (line in Coconut source)

def _start(start: T.Any) -> _Search:  #38 (line in Coconut source)
    return _Search(_just_one(Entry(0, (0, start, None))), PSQ.singleton(start, 0, 0))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #38 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def _next(search: _Search) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any, _Path]), _Search])]:  #42 (line in Coconut source)
    """The most promising path, and the search without it."""  #43 (line in Coconut source)
    while True:  #42 (line in Coconut source)
        _coconut_case_match_to_0 = uncons(search.waiting)  #43 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #45 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #45 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #45 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #45 (line in Coconut source)
                _coconut_case_match_check_0 = True  #45 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
            return nothing  #46 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #47 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut.unmatched  #47 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #47 (line in Coconut source)
                entry = _coconut.unmatched  #47 (line in Coconut source)
                rest = _coconut.unmatched  #47 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #47 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[0]  #47 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #47 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_2[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_2[1]  #47 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_case_match_check_0:  #47 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #47 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #47 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #47 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((entry, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
                length, x, path = entry.payload  #48 (line in Coconut source)
                without = search._replace(waiting=rest)  #49 (line in Coconut source)
                if length > _shortest(x, search):  #53 (line in Coconut source)
                    # (a shorter way there has been found since)
                    try:  #52 (line in Coconut source)
                        _coconut_tre_check_0 = _next is _coconut_recursive_func_0  #52 (line in Coconut source)
                    except _coconut.NameError:  #52 (line in Coconut source)
                        _coconut_tre_check_0 = False  #52 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #52 (line in Coconut source)
                        (search,) = (without,)  #52 (line in Coconut source)
                        continue  #52 (line in Coconut source)
                    else:  #52 (line in Coconut source)
                        return _coconut_tail_call_of(_next)(without)  #52 (line in Coconut source)
                return _coconut_tail_call_of(Just)(((length, x, path), without))  #54 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #44 (line in Coconut source)
                    _coconut.match_already_handled()  #44 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #44 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #44 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #44 (line in Coconut source)
                        _coconut.match_already_handled()  #44 (line in Coconut source)
                    else:  #44 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #44 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #44 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #44 (line in Coconut source)
        return None  #42 (line in Coconut source)
_coconut_recursive_func_0 = _next  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #42 (line in Coconut source)


def _shortest(x: T.Any, search: _Search) -> T.Any:  #58 (line in Coconut source)
    return fromJust(PSQ.lookup(x, search.best))[  #58 (line in Coconut source)
        0]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortest)  #58 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    def _worth_it(length: T.Any, known: Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]) -> bool:  #63 (line in Coconut source)
        """Whether a path is shorter than all of those with the same end so far."""  #63 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #63 (line in Coconut source)
            if _coconut.isinstance(known, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #63 (line in Coconut source)
                pass  #63 (line in Coconut source)
            elif _coconut.isinstance(known, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #63 (line in Coconut source)
                _coconut.match_unhandled(known)  #63 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(known))[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #63 (line in Coconut source)
                    pass  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                _coconut.match_must_be_total(known)  #63 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #66 (line in Coconut source)
        if _coconut.is_instance(known, _coconut_case_instance_0):  #66 (line in Coconut source)
            return True  #66 (line in Coconut source)
        if _coconut.isinstance(known, Just) and _coconut.bool():  #67 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(known))[0]  #67 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #67 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #67 (line in Coconut source)
            shortest = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
            return length < shortest  #67 (line in Coconut source)


        raise _coconut.NotImplementedError  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_match_params('2 length, known', {"length": 'T.Any', "known": 'Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]', "return": 'bool'})  #63 (line in Coconut source)
    def _worth_it(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """Whether a path is shorter than all of those with the same end so far."""  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 2:  #66 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #66 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #66 (line in Coconut source)
                        _coconut_match_check_0 = None  #66 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)

                return True  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("length" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #67 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #67 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #67 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #67 (line in Coconut source)
                            _coconut_match_set_name_shortest = _coconut_match_temp_7[0]  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #67 (line in Coconut source)
                        _coconut_match_check_0 = None  #67 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                length = _coconut_match_set_name_length  #67 (line in Coconut source)
                shortest = _coconut_match_set_name_shortest  #67 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #67 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(length, Just((shortest, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)

                return length < shortest  #67 (line in Coconut source)



        if not _coconut_match_check_0:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _worth_it', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #63 (line in Coconut source)




def _with_path(  #70 (line in Coconut source)
    search: _Search,  #71 (line in Coconut source)
    length: T.Any,  #72 (line in Coconut source)
    y: T.Any,  #73 (line in Coconut source)
    path: _Path,  #74 (line in Coconut source)
    guess: T.Any  #75 (line in Coconut source)
    ) -> _Search:  #76 (line in Coconut source)
    return _Search(  #77 (line in Coconut source)
        insert(Entry(length + guess, (length, y, (y, path))), search.waiting),  #78 (line in Coconut source)
        PSQ.insert(y, length, guess, search.best))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path)  #70 (line in Coconut source)


def _vertices(path: _Path) -> T.List[T.Any]:  #83 (line in Coconut source)
    # (each vertex in a path, and the rest of it, or None)
    return list(unfold(ident, path))[::-1]  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vertices)  #83 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _searched(  #88 (line in Coconut source)
    graph: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #89 (line in Coconut source)
    dist: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #90 (line in Coconut source)
    heur: _coconut.typing.Callable[[T.Any], T.Any],  #91 (line in Coconut source)
    goal: _coconut.typing.Callable[[T.Any], bool],  #92 (line in Coconut source)
    search: _Search  #93 (line in Coconut source)
    ) -> Maybe[T.List[T.Any]]:  #94 (line in Coconut source)
    _coconut_case_match_to_1 = _next(search)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_sentinel  #96 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #96 (line in Coconut source)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #96 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #96 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #96 (line in Coconut source)
            _coconut_case_match_check_1 = True  #96 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #96 (line in Coconut source)
        return nothing  #97 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #98 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_match_set_name_path = _coconut.unmatched  #98 (line in Coconut source)
            x = _coconut.unmatched  #98 (line in Coconut source)
            path = _coconut.unmatched  #98 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #98 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #98 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_temp_8[0]  #98 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #98 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10[0]  #98 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 3):  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[1]  #98 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_11[2]  #98 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #98 (line in Coconut source)
        if _coconut_case_match_check_1:  #98 (line in Coconut source)
            x = _coconut_match_set_name_x  #98 (line in Coconut source)
            path = _coconut_match_set_name_path  #98 (line in Coconut source)
        if _coconut_case_match_check_1 and not (goal(x)):  #98 (line in Coconut source)
            _coconut_case_match_check_1 = False  #98 (line in Coconut source)

        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #98 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just(((_, x, path), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                assert goal(x)  #98 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_vertices(path))  #99 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #100 (line in Coconut source)
            _coconut_match_set_name_length = _coconut.unmatched  #100 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #100 (line in Coconut source)
            _coconut_match_set_name_path = _coconut.unmatched  #100 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #100 (line in Coconut source)
            length = _coconut.unmatched  #100 (line in Coconut source)
            x = _coconut.unmatched  #100 (line in Coconut source)
            path = _coconut.unmatched  #100 (line in Coconut source)
            rest = _coconut.unmatched  #100 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_case_match_to_1 or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #100 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #100 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #100 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_temp_12[0]  #100 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #100 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13[0]  #100 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_13[1]  #100 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 3):  #100 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_14[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[1]  #100 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_14[2]  #100 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_1:  #100 (line in Coconut source)
            length = _coconut_match_set_name_length  #100 (line in Coconut source)
            x = _coconut_match_set_name_x  #100 (line in Coconut source)
            path = _coconut_match_set_name_path  #100 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #100 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #100 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just(((length, x, path), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #100 (line in Coconut source)
            @_coconut_tco  #101 (line in Coconut source)
            def longer(s: _Search, y: T.Any) -> _Search:  #101 (line in Coconut source)
                _coconut_where_total_0 = length + dist(x, y)  #112 (line in Coconut source)
                _coconut_where_known_0: T.Any = PSQ.lookup(y, s.best)  #113 (line in Coconut source)

                if _worth_it(_coconut_where_total_0, _coconut_where_known_0):  #109 (line in Coconut source)
                    return _coconut_tail_call_of(_with_path)(  #102 (line in Coconut source)
                            s,  #103 (line in Coconut source)
                            _coconut_where_total_0,  #104 (line in Coconut source)
                            y,  #105 (line in Coconut source)
                            path,  #106 (line in Coconut source)
                            heur(y) if (isinstance)(_coconut_where_known_0, Nothing) else _coconut_where_known_0.x[1])  #107 (line in Coconut source)
                return s  #109 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(longer, None, lambda: {"_Search": lambda: _Search, "T": lambda: T})  #101 (line in Coconut source)


            return _coconut_tail_call_of(_searched)(graph, dist, heur, goal, reduce(longer, graph(x), rest))  #115 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            x = path = _coconut_sentinel  #95 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #95 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #95 (line in Coconut source)
                _coconut.match_already_handled()  #95 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #95 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #95 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_1))[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #95 (line in Coconut source)
                    _coconut_exhaustiveness_field_3 = _coconut_exhaustiveness_field_2[0]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_3) == 3:  #95 (line in Coconut source)
                        _coconut.match_already_handled()  #95 (line in Coconut source)
                    else:  #95 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_3, _coconut_exhaustiveness_field_3 if not _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #95 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #95 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #95 (line in Coconut source)
            else:  #95 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #95 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_searched)  #88 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def aStar(  #118 (line in Coconut source)
    graph: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Iterable[_coconut_typevar_A_0]],  #119 (line in Coconut source)
    dist: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], T.Any],  #120 (line in Coconut source)
    heur: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any],  #121 (line in Coconut source)
    goal: _coconut.typing.Callable[[_coconut_typevar_A_0], bool],  #122 (line in Coconut source)
    start:  #123 (line in Coconut source)
    _coconut_typevar_A_0) -> Maybe[T.List[_coconut_typevar_A_0]]:  #124 (line in Coconut source)
    """
    aStar :: (Hashable a, Ord a, Ord c, Num c) => (a -> HashSet a) -> (a -> a -> c) -> (a -> c) -> (a -> Bool) -> a -> Maybe [a]
    -- given each vertex's neighbors, how far each of those is from it, a guess
    --  of how far a vertex is from the goal, which mustn't be more than it is,
    --  what the goal is, and where to start: the path, without the start
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(_searched)(graph, dist, heur, goal, _start(start))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aStar)  #118 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _searched_in(  #134 (line in Coconut source)
    graph: _coconut.typing.Callable[[T.Any], T.Any],  #135 (line in Coconut source)
    dist: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #136 (line in Coconut source)
    heur: _coconut.typing.Callable[[T.Any], T.Any],  #137 (line in Coconut source)
    goal: _coconut.typing.Callable[[T.Any], T.Any],  #138 (line in Coconut source)
    search: _Search  #139 (line in Coconut source)
    ) -> T.Any:  #140 (line in Coconut source)
    _coconut_case_match_to_2 = _next(search)  #141 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #142 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #142 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #142 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #142 (line in Coconut source)
            _coconut_case_match_check_2 = True  #142 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #142 (line in Coconut source)
        return _coconut_tail_call_of(pure)(nothing)  #143 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #144 (line in Coconut source)
            _coconut_match_set_name_length = _coconut.unmatched  #144 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #144 (line in Coconut source)
            _coconut_match_set_name_path = _coconut.unmatched  #144 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #144 (line in Coconut source)
            length = _coconut.unmatched  #144 (line in Coconut source)
            x = _coconut.unmatched  #144 (line in Coconut source)
            path = _coconut.unmatched  #144 (line in Coconut source)
            rest = _coconut.unmatched  #144 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #144 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #144 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #144 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #144 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17[0]  #144 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_17[1]  #144 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 3):  #144 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_18[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[1]  #144 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_18[2]  #144 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #144 (line in Coconut source)
        if _coconut_case_match_check_2:  #144 (line in Coconut source)
            length = _coconut_match_set_name_length  #144 (line in Coconut source)
            x = _coconut_match_set_name_x  #144 (line in Coconut source)
            path = _coconut_match_set_name_path  #144 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #144 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #144 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just(((length, x, path), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #144 (line in Coconut source)
            @_coconut_tco  #145 (line in Coconut source)
            def longer(s: _Search, y: T.Any) -> T.Any:  #145 (line in Coconut source)
                return _coconut_tail_call_of((bind))(dist(x, y), (lambda d: _longer_in(heur, s, length + d, y, path)))  #146 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(longer, None, lambda: {"_Search": lambda: _Search, "T": lambda: T})  #145 (line in Coconut source)


            return _coconut_tail_call_of((bind))(goal(x), (lambda found: (  #148 (line in Coconut source)
                pure(Just(_vertices(path)))  #149 (line in Coconut source)
                if found  #150 (line in Coconut source)
                else (bind)(graph(x), (lambda ys:  #151 (line in Coconut source)
                    ((bind)(  #153 (line in Coconut source)
                    foldM(longer, rest, list(ys)),  #152 (line in Coconut source)
                    _coconut_partial(_searched_in, graph, dist, heur, goal))))))))  #153 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #141 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #141 (line in Coconut source)
                _coconut.match_already_handled()  #141 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #141 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #141 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_2))[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_4) == 2:  #141 (line in Coconut source)
                    _coconut_exhaustiveness_field_5 = _coconut_exhaustiveness_field_4[0]  #141 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_5) == 3:  #141 (line in Coconut source)
                        _coconut.match_already_handled()  #141 (line in Coconut source)
                    else:  #141 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_5, _coconut_exhaustiveness_field_5 if not _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #141 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_5)  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_4, _coconut_exhaustiveness_field_4 if not _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #141 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #141 (line in Coconut source)
            else:  #141 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #141 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_searched_in)  #134 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _longer_in(  #158 (line in Coconut source)
    heur: _coconut.typing.Callable[[T.Any], T.Any],  #159 (line in Coconut source)
    search: _Search,  #160 (line in Coconut source)
    length: T.Any,  #161 (line in Coconut source)
    y: T.Any,  #162 (line in Coconut source)
    path: _Path  #163 (line in Coconut source)
    ) -> T.Any:  #164 (line in Coconut source)
    _coconut_where_known_1: T.Any = PSQ.lookup(y, search.best)  #172 (line in Coconut source)


    if not _worth_it(length, _coconut_where_known_1):  #167 (line in Coconut source)
        return _coconut_tail_call_of(pure)(search)  #167 (line in Coconut source)
    if (isinstance)(_coconut_where_known_1, Just):  #169 (line in Coconut source)
        return _coconut_tail_call_of((pure))(_with_path(search, length, y, path, _coconut_where_known_1.x[1]))  #168 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_with_path, search, length, y, path), heur(y))  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_longer_in)  #158 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def aStarM(  #175 (line in Coconut source)
    graph: _coconut.typing.Callable[[T.Any], T.Any],  #176 (line in Coconut source)
    dist: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #177 (line in Coconut source)
    heur: _coconut.typing.Callable[[T.Any], T.Any],  #178 (line in Coconut source)
    goal: _coconut.typing.Callable[[T.Any], T.Any],  #179 (line in Coconut source)
    start: T.Any  #180 (line in Coconut source)
    ) -> T.Any:  #181 (line in Coconut source)
    """
    aStarM :: (Monad m, Hashable a, Ord a, Ord c, Num c) => (a -> m (HashSet a)) -> (a -> a -> m c) -> (a -> m c) -> (a -> m Bool) -> m a -> m (Maybe [a])
    -- aStar, for when finding out about the graph takes effects
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of((bind))(start, (lambda x: _searched_in(graph, dist, heur, goal, _start(x))))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aStarM)  #175 (line in Coconut source)


__all__ = ["aStar", "aStarM"]  #189 (line in Coconut source)
