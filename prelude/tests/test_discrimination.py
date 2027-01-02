#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x933d977f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_discrimination.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Discrimination."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import random  #3 (line in Coconut source)

from prelude.base.classes import mappend  #5 (line in Coconut source)
from prelude.base.classes import mempty  #5 (line in Coconut source)
from prelude.base.types import EQ  #6 (line in Coconut source)
from prelude.base.types import GT  #6 (line in Coconut source)
from prelude.base.types import LT  #6 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.Discrimination import Group  #7 (line in Coconut source)
from prelude.Data.Discrimination import Sort  #7 (line in Coconut source)
from prelude.Data.Discrimination import disc  #7 (line in Coconut source)
from prelude.Data.Discrimination import inner  #7 (line in Coconut source)
from prelude.Data.Discrimination import joining  #7 (line in Coconut source)
from prelude.Data.Discrimination import leftOuter  #7 (line in Coconut source)
from prelude.Data.Discrimination import outer  #7 (line in Coconut source)
from prelude.Data.Discrimination import rightOuter  #7 (line in Coconut source)
from prelude.Data.Discrimination import grouping  #7 (line in Coconut source)
from prelude.Data.Discrimination import groupingEq  #7 (line in Coconut source)
from prelude.Data.Discrimination import hashing  #7 (line in Coconut source)
from prelude.Data.Discrimination import runGroup  #7 (line in Coconut source)
from prelude.Data.Discrimination import sorting  #7 (line in Coconut source)
from prelude.Data.Discrimination import sortingBag  #7 (line in Coconut source)
from prelude.Data.Discrimination import sortingCompare  #7 (line in Coconut source)
from prelude.Data.Discrimination import sortingNat  #7 (line in Coconut source)
from prelude.Data.Discrimination import sortingSet  #7 (line in Coconut source)
from prelude.Data.Discrimination import sortWith  #7 (line in Coconut source)
from prelude.Data.Discrimination import toMap  #7 (line in Coconut source)
from prelude.Data.Discrimination import toMapWith  #7 (line in Coconut source)
from prelude.Data.Discrimination import toMapWithKey  #7 (line in Coconut source)
from prelude.Data.Discrimination import toSet  #7 (line in Coconut source)
from prelude.Data.Discrimination import desc  #7 (line in Coconut source)
from prelude.Data.Discrimination import groupWith  #7 (line in Coconut source)
from prelude.Data.Discrimination import nubWith  #7 (line in Coconut source)
import prelude.Data.Discrimination as D  #34 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #35 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import choose  #36 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import conquer  #36 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import divide  #36 (line in Coconut source)
from prelude.Data.Functor.Contravariant.Divisible import lose  #36 (line in Coconut source)


def _numbered(xs):  #39 (line in Coconut source)
    return [(x, i) for i, x in enumerate(xs)]  #39 (line in Coconut source)



def test_grouping():  #42 (line in Coconut source)
    assert D.group(["b", "a", "b"]) == [["b", "b"], ["a",]] and D.group([]) == []  #43 (line in Coconut source)
    assert groupWith((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ())), range(7)) == [[0, 3, 6], [1, 4], [2, 5]]  #44 (line in Coconut source)
    assert D.nub([3, 1, 3, 2, 1]) == [3, 1, 2]  #45 (line in Coconut source)
    assert nubWith(len, ["a", "b", "cc"]) == ["a", "cc"]  #46 (line in Coconut source)
    # (whatever has == in Haskell, hashable or not)
    odd = [[1, [2,]], (1, [2,]), {"a": [1,]}, Just([1,]), Just([2,]), {1, 2}]  #48 (line in Coconut source)
    assert [len(xs) for xs in D.group(odd[1:] * 2)] == [2,] * 5  #49 (line in Coconut source)
    assert groupingEq([1, [2,]], [1, [2,]]) and not groupingEq(Left([1,]), Right([1,]))  #50 (line in Coconut source)
    assert runGroup(hashing, [(1, "a"), (1.0, "b")]) == [["a", "b"],]  #51 (line in Coconut source)



def test_group_is_divisible():  #54 (line in Coconut source)
    both = divide(ident, contramap(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), grouping), conquer)  #55 (line in Coconut source)
    assert runGroup(both, _numbered([("a", 1), ("B", 2), ("A", 3)])) == [[0, 2], [1,]]  #56 (line in Coconut source)
    either = choose(lambda x: Left(x) if x < 0 else Right(x), conquer, grouping)  #57 (line in Coconut source)
    assert runGroup(either, _numbered([-1, 1, -2, 2, 1])) == [[0, 2], [1, 4], [3,]]  #58 (line in Coconut source)
    assert runGroup(  #59 (line in Coconut source)
        mappend(contramap((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ())), grouping), contramap((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ())), grouping)),  #60 (line in Coconut source)
        _numbered(range(7))  #61 (line in Coconut source)
        ) == [[0, 6], [1,], [2,], [3,], [4,], [5,]]  #62 (line in Coconut source)
    assert runGroup(mappend(mempty, grouping), _numbered([1, 2])) == [[0,], [1,]]  #63 (line in Coconut source)



def test_sorting():  #66 (line in Coconut source)
    rng = random.Random(1)  #67 (line in Coconut source)
    numbers = [rng.randrange(-50, 50) for _ in range(500)]  #68 (line in Coconut source)
    texts = [rng.choice(["", "a", "ab", "b", "ba"]) for _ in range(100)]  #69 (line in Coconut source)
    lists = [[rng.randrange(3) for _ in range(rng.randrange(4))] for _ in range(100)]  #70 (line in Coconut source)
    assert [D.sort(xs) for xs in [numbers, texts, lists, []]] == [  #71 (line in Coconut source)
        sorted(xs) for xs in [numbers, texts, lists, []]]  #72 (line in Coconut source)
    # (it's stable)
    assert sortWith(abs, [2, -1, 1, -2]) == [-1, 1, 2, -2]  #75 (line in Coconut source)
    assert D.sort([Just(2), nothing, Just(1)]) == [nothing, Just(1), Just(2)]  #76 (line in Coconut source)
    assert sorting.runSort(_numbered("bab")) == [[1,], [0, 2]]  #77 (line in Coconut source)
    assert sortingNat(3).runSort(_numbered([3, 0, 3])) == [[1,], [0, 2]]  #78 (line in Coconut source)
    assert desc(sorting).runSort(_numbered("bab")) == [[0, 2], [1,]]  #79 (line in Coconut source)
    assert [sortingCompare(1, y) for y in (0, 1, 2)] == [GT(), EQ(), LT()]  #80 (line in Coconut source)



def test_sort_is_divisible():  #83 (line in Coconut source)
    rows = [("x", 1), ("y", 2), ("x", 2), ("y", 1), ("x", 2)]  #84 (line in Coconut source)
    order = divide(ident, desc(sorting), sorting)  #85 (line in Coconut source)
    assert order.runSort(_numbered(rows)) == [[3,], [1,], [0,], [2, 4]]  #86 (line in Coconut source)
    assert divide(ident, conquer, sorting).runSort(_numbered(rows)) == [  #87 (line in Coconut source)
        [0, 3],  #88 (line in Coconut source)
        [1, 2, 4]]  #89 (line in Coconut source)
    by_parity = mappend(contramap((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ())), sorting), desc(sorting))  #91 (line in Coconut source)
    assert by_parity.runSort(_numbered(range(4))) == [[2,], [0,], [3,], [1,]]  #92 (line in Coconut source)
    either = choose(lambda x: Left(x) if x > 0 else Right(-x), sorting, sorting)  #93 (line in Coconut source)
    assert either.runSort(_numbered([-1, 1, -2, 2])) == [[1,], [3,], [0,], [2,]]  #94 (line in Coconut source)
    assert choose(Right, lose(ident), sorting).runSort(_numbered([2, 1])) == [[1,], [0,]]  #95 (line in Coconut source)
    assert mappend(mempty, sorting).runSort(_numbered([2, 1])) == [[1,], [0,]]  #96 (line in Coconut source)
    assert Sort.__mempty__().runSort([]) == []  #97 (line in Coconut source)



def test_sorting_collections():  #100 (line in Coconut source)
    bags = [[2, 1], [1, 2, 1], [1, 2], [], [2, 1, 1], [1, 1]]  #101 (line in Coconut source)
    assert sortingBag(sorting).runSort(_numbered(bags)) == [[3,], [5,], [1, 4], [0, 2]]  #102 (line in Coconut source)
    assert sortingSet(sorting).runSort(_numbered(bags)) == [[3,], [5,], [0, 1, 2, 4]]  #103 (line in Coconut source)



def test_containers():  #106 (line in Coconut source)
    pairs = [("b", 1), ("a", 2), ("b", 3)]  #107 (line in Coconut source)
    assert list(toMap(pairs).items()) == [("a", 2), ("b", 3)]  #108 (line in Coconut source)
    assert toMapWith((_coconut_minus), pairs) == {"a": 2, "b": 2}  #109 (line in Coconut source)
    assert toMapWithKey(lambda k, new, old: len(k) * 100 + new * 10 + old, pairs) == {  #110 (line in Coconut source)
        "a": 2, "b": 131}  #111 (line in Coconut source)
    assert toSet([1, 2, 1]) == {1, 2}  #113 (line in Coconut source)



def test_joining():  #116 (line in Coconut source)
    people = [("ann", 1), ("bob", 2), ("cat", 3), ("dan", 1)]  #117 (line in Coconut source)
    pets = [(1, "rex"), (3, "tom"), (3, "kit"), (4, "sam")]  #118 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #119 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_match_set_name_who = _coconut.unmatched  #119 (line in Coconut source)
            _coconut_match_set_name_pet = _coconut.unmatched  #119 (line in Coconut source)
            who = _coconut.unmatched  #119 (line in Coconut source)
            pet = _coconut.unmatched  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((who, _), (_, pet))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #119 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[1]  #119 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((who, _), (_, pet))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((who, _), (_, pet))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
        _coconut_match_set_name_who = _coconut_match_temp_0[0]  #119 (line in Coconut source)
        _coconut_match_set_name_pet = _coconut_match_temp_1[1]  #119 (line in Coconut source)
        if _coconut_match_kwargs:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((who, _), (_, pet))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
        who = _coconut_match_set_name_who  #119 (line in Coconut source)
        pet = _coconut_match_set_name_pet  #119 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #119 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((who, _), (_, pet))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)
        return who + "-" + pet  #119 (line in Coconut source)

    name = (_coconut_lambda_0)  #119 (line in Coconut source)
    args = (_coconut.operator.itemgetter((1)), _coconut.operator.itemgetter((0)), people, pets)  #120 (line in Coconut source)
    together = [["ann-rex", "dan-rex"], ["cat-tom", "cat-kit"]]  #121 (line in Coconut source)
    assert inner(sorting, name, *args) == together == inner(grouping, name, *args)  #122 (line in Coconut source)
    assert leftOuter(sorting, name, _coconut.operator.itemgetter((0)), *args) == [together[0], ["bob",], together[1]]  #123 (line in Coconut source)
    assert rightOuter(sorting, name, _coconut.operator.itemgetter((1)), *args) == [*together, ["sam",]]  #124 (line in Coconut source)
    assert outer(sorting, name, _coconut.operator.itemgetter((0)), _coconut.operator.itemgetter((1)), *args) == [  #125 (line in Coconut source)
        together[0], ["bob",], together[1], ["sam",]]  #126 (line in Coconut source)
    assert joining(grouping, lambda xs, ys: (len(xs), len(ys)), *args) == [  #128 (line in Coconut source)
        (2, 1), (1, 0), (1, 2), (0, 1)]  #129 (line in Coconut source)
    assert disc(Group(ident), [(1, 2),]) == [[2,],]  #131 (line in Coconut source)
