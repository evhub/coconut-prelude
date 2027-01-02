#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4cb60de8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_diff.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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

import difflib  #1 (line in Coconut source)
import random  #2 (line in Coconut source)

from prelude import Just  #4 (line in Coconut source)
from prelude import Nothing  #4 (line in Coconut source)
from prelude import fmap  #4 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #5 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Algorithm.Diff")  # NOQA  #6 (line in Coconut source)
from prelude.Data.Algorithm.Diff import *  # NOQA  #6 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #6 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Algorithm.DiffContext")  # NOQA  #7 (line in Coconut source)
from prelude.Data.Algorithm.DiffContext import *  # NOQA  #7 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA  #7 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Data.Algorithm.DiffOutput")  # NOQA  #8 (line in Coconut source)
from prelude.Data.Algorithm.DiffOutput import *  # NOQA  #8 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA  #8 (line in Coconut source)


def test_diff():  #11 (line in Coconut source)
    assert getDiff("abc", "abd") == [  #12 (line in Coconut source)
        Both("a", "a"), Both("b", "b"), First("c"), Second("d")]  #13 (line in Coconut source)
    assert getGroupedDiff("abc", "abd") == [  #15 (line in Coconut source)
        Both(["a", "b"], ["a", "b"]), First(["c",]), Second(["d",])]  #16 (line in Coconut source)
    assert getDiff("", "") == []  #18 (line in Coconut source)
    assert getDiff("", "a") == [Second("a"),]  #19 (line in Coconut source)
    assert getGroupedDiff("abc", "") == [First(["a", "b", "c"]),]  #20 (line in Coconut source)
    assert getDiffBy(lambda x, y: x == len(y), [1, 2, 3], ["a", "bcd"]) == [  #21 (line in Coconut source)
        Both(1, "a"), First(2), Both(3, "bcd")]  #22 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Both(1, 2)) == Both(1, 3)  #24 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), First(1)) == First(1)  #25 (line in Coconut source)
    assert bimap(str, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Both(1, 2)) == Both("1", 3)  #26 (line in Coconut source)



def test_diff_is_shortest():  #29 (line in Coconut source)
    rng = random.Random(0)  #30 (line in Coconut source)
    cases = [(  #31 (line in Coconut source)
            [rng.randrange(3) for _ in range(rng.randrange(9))],  #33 (line in Coconut source)
            [rng.randrange(3) for _ in range(rng.randrange(9))])  #34 (line in Coconut source)
        for _ in range(200)]  #36 (line in Coconut source)
    diffs = [getDiff(xs, ys) for xs, ys in cases]  #38 (line in Coconut source)
    assert [[d.first for d in diff if not (isinstance)(d, Second)] for diff in diffs] == [  #39 (line in Coconut source)
        xs for xs, _ in cases]  #40 (line in Coconut source)
    assert [[d.second for d in diff if not (isinstance)(d, First)] for diff in diffs] == [  #42 (line in Coconut source)
        ys for _, ys in cases]  #43 (line in Coconut source)
    assert [len([d for d in diff if (isinstance)(d, Both)]) for diff in diffs] == [  #45 (line in Coconut source)
        _common(xs, ys) for xs, ys in cases]  #46 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def _common(xs: _coconut.typing.Sequence[int], ys: _coconut.typing.Sequence[int]) -> int:  #50 (line in Coconut source)
        """The length of the longest common subsequence."""  #50 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #53 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 0:  #53 (line in Coconut source)
            return 0  #53 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #54 (line in Coconut source)
        if _coconut.isinstance(ys, _coconut.abc.Sequence) and not _coconut.isinstance(ys, (_coconut.str, _coconut.bytes)) and _coconut.len(ys) == 0:  #54 (line in Coconut source)
            return 0  #54 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #55 (line in Coconut source)
        _coconut_case_item_0 = xs  #55 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #55 (line in Coconut source)
        _coconut_case_item_1 = ys  #55 (line in Coconut source)
        if _coconut.bool():  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #55 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #55 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #55 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(_coconut_case_item_0)[1:]  #55 (line in Coconut source)
            _coconut_case_ys_0 = _coconut.list(_coconut_case_item_1)[1:]  #55 (line in Coconut source)
            return 1 + _common(_coconut_case_xs_0, _coconut_case_ys_0)  #55 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #56 (line in Coconut source)
        _coconut_case_item_3 = xs  #56 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #56 (line in Coconut source)
        _coconut_case_item_4 = ys  #56 (line in Coconut source)
        if _coconut.bool():  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #56 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #56 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) >= 1  #56 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.list(_coconut_case_item_3)[1:]  #56 (line in Coconut source)
            y = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            _coconut_case_ys_1 = _coconut.list(_coconut_case_item_4)[1:]  #56 (line in Coconut source)
            return max(_common([_coconut_case_x_1,] + _coconut_case_xs_1, _coconut_case_ys_1), _common(_coconut_case_xs_1, [y,] + _coconut_case_ys_1))  #56 (line in Coconut source)


        raise _coconut.NotImplementedError  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('2 xs, ys', {"xs": '_coconut.typing.Sequence[int]', "ys": '_coconut.typing.Sequence[int]', "return": 'int'})  #50 (line in Coconut source)
    def _common(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
        """The length of the longest common subsequence."""  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if not TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #53 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #53 (line in Coconut source)
                if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #53 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)

                    return 0  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #54 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #54 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)

                return 0  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if not TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_0 >= 1 else -1  #55 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #55 (line in Coconut source)
                if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #55 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) >= 1) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) >= 1):  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #55 (line in Coconut source)
                        x = _coconut_match_set_name_x  #55 (line in Coconut source)
                        if _coconut_match_temp_3[0] == x:  #55 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut.list(_coconut_match_temp_2)[1:]  #55 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.list(_coconut_match_temp_3)[1:]  #55 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_4  #55 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_5  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #55 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #55 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #55 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + xs, [==x] + ys)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)

                    return 1 + _common(xs, ys)  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #56 (line in Coconut source)
                if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) >= 1) and ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #56 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #56 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[0]  #56 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_6)[1:]  #56 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_7)[1:]  #56 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_8  #56 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_9  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    x = _coconut_match_set_name_x  #56 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #56 (line in Coconut source)
                    y = _coconut_match_set_name_y  #56 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #56 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + xs, [y] + ys)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                    return _coconut_tail_call_of(max)(_common([x,] + xs, ys), _common(xs, [y,] + ys))  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _common', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




def test_long_diff():  #59 (line in Coconut source)
    old = list(range(5000))  #60 (line in Coconut source)
    assert getGroupedDiff(old, old[:2500] + [-1,] + old[2501:]) == [  #61 (line in Coconut source)
        Both(old[:2500], old[:2500]),  #62 (line in Coconut source)
        First([2500,]),  #63 (line in Coconut source)
        Second([-1,]),  #64 (line in Coconut source)
        Both(old[2501:], old[2501:])]  #65 (line in Coconut source)



old_lines = ["a", "b", "c", "d", "e", "f", "g", "h", "i"]  #69 (line in Coconut source)
new_lines = ["a", "B", "c", "d", "e", "f", "h", "i", "j", "k"]  #70 (line in Coconut source)
operations = [  #71 (line in Coconut source)
    Change(LineRange((2, 2), ["b",]), LineRange((2, 2), ["B",])),  #72 (line in Coconut source)
    Deletion(LineRange((7, 7), ["g",]), 6),  #73 (line in Coconut source)
    Addition(LineRange((9, 10), ["j", "k"]), 9)]  #74 (line in Coconut source)


def test_diff_output():  #78 (line in Coconut source)
    diff = getGroupedDiff(old_lines, new_lines)  #79 (line in Coconut source)
    assert diffToLineRanges(diff) == operations  #80 (line in Coconut source)
    assert ppDiff(diff) == "2c2\n< b\n---\n> B\n7d6\n< g\n9a9,10\n> j\n> k\n"  #81 (line in Coconut source)
    assert parsePrettyDiffs(ppDiff(diff)) == operations  #82 (line in Coconut source)
    assert parsePrettyDiffs("nonsense\n7d6\n< g\n") == operations[1:2]  #83 (line in Coconut source)



def test_context_diff():  #86 (line in Coconut source)
    assert unNumberContextDiff(getContextDiff(Just(1), old_lines, new_lines)) == [  #87 (line in Coconut source)
        [Both(["a",], ["a",]), First(["b",]), Second(["B",]), Both(["c",], ["c",])], [  #88 (line in Coconut source)
            Both(["f",], ["f",]),  #90 (line in Coconut source)
            First(["g",]),  #91 (line in Coconut source)
            Both(["h", "i"], ["h", "i"]),  #92 (line in Coconut source)
            Second(["j", "k"])]]  #93 (line in Coconut source)
    assert getContextDiff(Just(3), "same", "same") == []  #96 (line in Coconut source)
    assert len(getContextDiff(Nothing(), old_lines, new_lines)) == 1  #97 (line in Coconut source)
    assert prettyContextDiff("old", "new", getContextDiff(Just(1), old_lines, new_lines)) == "".join(  #98 (line in Coconut source)
        [line if line.endswith("\n") else line + "\n"  #99 (line in Coconut source)
        for line in difflib.unified_diff(  #100 (line in Coconut source)
            old_lines, new_lines, "old", "new", n=1, lineterm="")])  #101 (line in Coconut source)
    assert (unNumberContextDiff)(getContextDiff(Just(0), "axb", "ayb")) == [  #104 (line in Coconut source)
        [First(["x",]), Second(["y",])],]  #105 (line in Coconut source)
