#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbce7207d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_sequence_nonempty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Sequence.NonEmpty."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import prelude.Data.Sequence as Seq  #5 (line in Coconut source)
import prelude.Data.Sequence.NonEmpty as NE  #6 (line in Coconut source)
from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import compare  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import traverse  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #8 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #9 (line in Coconut source)
from prelude.Data.Sequence.NonEmpty import NESeq  #10 (line in Coconut source)
from prelude.Data.These import That  #11 (line in Coconut source)
from prelude.Data.These import These  #11 (line in Coconut source)
from prelude.Data.These import This  #11 (line in Coconut source)
from prelude.tests.helpers import raised  #12 (line in Coconut source)


s = NE.fromList([3, 1, 2])  #15 (line in Coconut source)


def same(x: T.Any, y: T.Any) -> bool:  #18 (line in Coconut source)
    return x == y and type(x) is type(y)  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(same)  #18 (line in Coconut source)


def test_from_and_to() -> None:  #21 (line in Coconut source)
    assert same(NE.nonEmptySeq(Seq.Seq(1)), Just(NESeq(1)))  #22 (line in Coconut source)
    assert NE.nonEmptySeq(Seq.empty) == nothing  #23 (line in Coconut source)
    assert same(NE.toSeq(s), Seq.Seq(3, 1, 2))  #24 (line in Coconut source)
    assert [NE.withNonEmpty(0, NE.head, x) for x in (Seq.Seq(5), Seq.empty)] == [5, 0]  #25 (line in Coconut source)
    assert same(NE.unsafeFromSeq(Seq.Seq(1)), NESeq(1))  #26 (line in Coconut source)
    assert same(NE.insertSeqAt(4, "x", Seq.empty), NESeq("x"))  #27 (line in Coconut source)
    assert same(NE.fromList(NonEmpty(3, [1, 2])), s)  #28 (line in Coconut source)
    assert "empty" in str(raised(lambda: NE.fromList([])))  #29 (line in Coconut source)
    assert show(s) == "fromList [3,1,2]"  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_from_and_to)  #21 (line in Coconut source)


def test_instances() -> None:  #33 (line in Coconut source)
    assert same(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), s), NESeq(4, 2, 3))  #34 (line in Coconut source)
    assert same((_coconut_op_U3e_U3e_U3e_U3d)(s, (lambda x: Seq.replicate(x, x))), NESeq(3, 3, 3, 1, 2, 2))  #35 (line in Coconut source)
    assert same((_coconut_op_U3c_U3e)(s, Seq.Seq(9)), NESeq(3, 1, 2, 9))  #36 (line in Coconut source)
    assert same(unIO(traverse(lambda x: IO(lambda: x * 2), s)), NESeq(6, 2, 4))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances)  #33 (line in Coconut source)


def test_making() -> None:  #40 (line in Coconut source)
    assert (  #41 (line in Coconut source)
        NE.singleton(1)  #42 (line in Coconut source)
        == NE.cons(1, Seq.empty)  #43 (line in Coconut source)
        == NE.snoc(Seq.empty, 1)  #44 (line in Coconut source)
        == NE.append(Seq.empty, NESeq(1))  #45 (line in Coconut source)
        == NESeq(1))  #46 (line in Coconut source)
    assert NE.fromFunction(3, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))) == NESeq(0, 2, 4)  #48 (line in Coconut source)
    assert (  #49 (line in Coconut source)
        NE.replicate(2, "a") == unIO(NE.replicateA(2, IO(lambda: "a"))) == NESeq("a", "a"))  #50 (line in Coconut source)
    assert NE.cycleTaking(5, s) == NESeq(3, 1, 2, 3, 1)  #52 (line in Coconut source)
    assert NE.iterateN(3, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), 1) == NESeq(1, 2, 4)  #53 (line in Coconut source)
    down = lambda n: (n, Just(n - 1) if n > 1 else nothing)  #54 (line in Coconut source)
    assert NE.unfoldr(down, 3) == NESeq(3, 2, 1)  #55 (line in Coconut source)
    assert NE.unfoldl(lambda n: (down(n)[1], n), 3) == NESeq(1, 2, 3)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making)  #40 (line in Coconut source)


def test_parts() -> None:  #59 (line in Coconut source)
    assert (NE.head(s), NE.tail(s), NE.last(s), NE.init(s)) == (  #60 (line in Coconut source)
        3, Seq.Seq(1, 2), 2, Seq.Seq(3, 1))  #61 (line in Coconut source)
    assert NE.tails(s) == NESeq(s, NESeq(1, 2), NESeq(2))  #63 (line in Coconut source)
    assert NE.inits(s) == NESeq(NESeq(3), NESeq(3, 1), s)  #64 (line in Coconut source)
    assert NE.chunksOf(2, s) == NESeq(NESeq(3, 1), NESeq(2))  #65 (line in Coconut source)
    assert NE.spanl((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), s) == NE.splitAt(1, s) == These(NESeq(3), NESeq(1, 2))  #66 (line in Coconut source)
    assert [NE.spanl((_coconut_complex_partial(_coconut.operator.gt, {1: n}, 2, ())), s) for n in (0, 5)] == [This(s), That(s)]  #67 (line in Coconut source)
    assert NE.breakl((_coconut_complex_partial(_coconut.operator.eq, {1: 2}, 2, ())), s) == These(NESeq(3, 1), NESeq(2))  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #69 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #69 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #69 (line in Coconut source)
            x = _coconut_sentinel  #69 (line in Coconut source)
            y = _coconut_sentinel  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #69 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #69 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #69 (line in Coconut source)
        if _coconut_match_kwargs:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        x = _coconut_match_set_name_x  #69 (line in Coconut source)
        y = _coconut_match_set_name_y  #69 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #69 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
        return _coconut_tail_call_of(These)(NESeq(*x), NESeq(*y))  #70 (line in Coconut source)

    assert NE.spanr((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), s) == ((_coconut_lambda_0))(Seq.spanr((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), s))  #69 (line in Coconut source)
    assert NE.partition((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), s) == These(NESeq(3, 2), NESeq(1))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #59 (line in Coconut source)


def test_changing() -> None:  #75 (line in Coconut source)
    assert NE.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 0, s) == NE.update(0, 4, s) == NESeq(4, 1, 2)  #76 (line in Coconut source)
    assert NE.insertAt(1, 9, s) == NESeq(3, 9, 1, 2)  #77 (line in Coconut source)
    assert NE.mapWithIndex((_coconut_comma_op), s) == NESeq((0, 3), (1, 1), (2, 2))  #78 (line in Coconut source)
    assert same(unIO(NE.traverseWithIndex(lambda i, x: IO(lambda: i * x), s)), NESeq(0, 1, 4))  #79 (line in Coconut source)
    assert NE.reverse(s) == NESeq(2, 1, 3)  #80 (line in Coconut source)
    assert NE.intersperse(0, s) == NESeq(3, 0, 1, 0, 2)  #81 (line in Coconut source)
    assert NE.scanl((_coconut.operator.add), 0, s) == NESeq(0, 3, 4, 6)  #82 (line in Coconut source)
    assert NE.scanl1((_coconut.operator.add), s) == NESeq(3, 4, 6)  #83 (line in Coconut source)
    assert NE.scanr((_coconut.operator.add), 0, s) == NESeq(6, 3, 2, 0)  #84 (line in Coconut source)
    assert NE.scanr1((_coconut.operator.add), s) == NESeq(6, 3, 2)  #85 (line in Coconut source)
    assert NE.sort(s) == NE.sortBy(compare, s) == NE.sortOn(ident, s) == NESeq(1, 2, 3)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing)  #75 (line in Coconut source)


def test_zips() -> None:  #89 (line in Coconut source)
    t = NESeq("a", "b")  #90 (line in Coconut source)
    assert NE.zip(s, t) == NESeq((3, "a"), (1, "b"))  #91 (line in Coconut source)
    assert NE.unzip(NE.zip(s, t)) == (NESeq(3, 1), t)  #92 (line in Coconut source)
    assert NE.zipWith3(lambda x, y, z: y * x + z, s, t, t) == NESeq("aaaa", "bb")  #93 (line in Coconut source)
    assert NE.zip3(s, t, t) == NESeq((3, "a", "a"), (1, "b", "b"))  #94 (line in Coconut source)
    assert NE.zip4(s, t, t, s) == NESeq((3, "a", "a", 3), (1, "b", "b", 1))  #95 (line in Coconut source)


# (pure's type is only known from the elements' actions, of which there's always one)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zips)  #89 (line in Coconut source)


def test_traverse_pure() -> None:  #99 (line in Coconut source)
    assert unIO((_coconut_op_U3e_U3e_U3e_U3d)(traverse(pure, s), (lambda x: IO(lambda: x)))) == s  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traverse_pure)  #99 (line in Coconut source)
