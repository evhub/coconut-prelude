#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf001543b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_zipper_wrap_ini.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.CircularList, Data.IMap, Data.Text.Zipper, Text.Wrap, and Data.Ini.Config."""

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

from prelude import Just  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Maybe  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import alt  #5 (line in Coconut source)
from prelude import either  #5 (line in Coconut source)
from prelude import error  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
import prelude.Data.CircularList as C  #8 (line in Coconut source)
import prelude.Data.IMap as M  #9 (line in Coconut source)
import prelude.Data.Ini.Config as I  #10 (line in Coconut source)
import prelude.Data.Ini.Config.Bidir as B  #11 (line in Coconut source)
import prelude.Data.Text.Zipper as Z  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #15 (line in Coconut source)
from prelude.Data.IMap import Run  #16 (line in Coconut source)
from prelude.Data.Ini.Config import IniParser  #17 (line in Coconut source)
from prelude.Data.Ini.Config import SectionParser  #17 (line in Coconut source)
from prelude.Data.Ini.Config.Bidir import _coconut_op_U3c_U2e_U3d_U3e  #18 (line in Coconut source)
from prelude.Data.Ini.Config.Bidir import _coconut_op_U3c_U2e_U3d_U3f_U3e  #18 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import lookupInSection  #19 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import parseRawIni  #19 (line in Coconut source)
from prelude.Data.Ini.Config.Raw import printRawIni  #19 (line in Coconut source)
from prelude.Data.Text.Zipper.Generic.Words import deleteWord  #20 (line in Coconut source)
from prelude.Data.Text.Zipper.Generic.Words import deletePrevWord  #20 (line in Coconut source)
from prelude.Data.Text.Zipper.Generic.Words import moveWordLeft  #20 (line in Coconut source)
from prelude.Data.Text.Zipper.Generic.Words import moveWordRight  #20 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #23 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #23 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #23 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #23 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #23 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #23 (line in Coconut source)
from prelude.Text.Wrap import FillIndent  #31 (line in Coconut source)
from prelude.Text.Wrap import FillPrefix  #31 (line in Coconut source)
from prelude.Text.Wrap import FillAll  #31 (line in Coconut source)
from prelude.Text.Wrap import defaultWrapSettings  #31 (line in Coconut source)
from prelude.Text.Wrap import wrapText  #31 (line in Coconut source)
from prelude.Text.Wrap import wrapTextToLines  #31 (line in Coconut source)


# data-clist:


def test_circular_lists():  #39 (line in Coconut source)
    xs = C.fromList([1, 2, 3, 4])  #40 (line in Coconut source)
    assert (C.focus(xs), C.focus(C.rotR(xs)), C.focus(C.rotL(xs)), C.focus(C.empty)) == (  #41 (line in Coconut source)
        Just(1), Just(2), Just(4), nothing)  #42 (line in Coconut source)
    assert C.toList(C.rotN(-1, xs)) == [4, 1, 2, 3]  #44 (line in Coconut source)
    assert (C.leftElements(xs), C.rightElements(xs)) == ([1, 4, 3, 2], [1, 2, 3, 4])  #45 (line in Coconut source)
    assert list(_coconut_iter_getitem(C.toInfList(xs), _coconut.slice(None, 6))) == [1, 2, 3, 4, 1, 2]  #46 (line in Coconut source)
    assert C.toList(C.insertR(9, xs)) == [9, 1, 2, 3, 4]  #47 (line in Coconut source)
    assert C.toList(C.insertL(9, xs)) == [9, 2, 3, 4, 1]  #48 (line in Coconut source)
    assert C.toList(C.removeR(xs)) == [2, 3, 4]  #49 (line in Coconut source)
    assert C.toList(C.removeL(xs)) == [4, 2, 3]  #50 (line in Coconut source)
    assert C.rotateTo(3, xs).__fmap__(C.toList) == Just([3, 4, 1, 2])  #51 (line in Coconut source)
    assert C.rotateTo(5, xs) == nothing  #52 (line in Coconut source)
    assert C.toList(C.filterR((lambda x: x % 2 == 0), xs)) == [2, 4]  #53 (line in Coconut source)
    assert C.toList(C.filterL((lambda x: x % 2 == 0), xs)) == [4, 2]  #54 (line in Coconut source)
    assert C.size(xs) == 4 and not C.isEmpty(xs)  #55 (line in Coconut source)



def test_circular_lists_are_equal_after_rotating():  #58 (line in Coconut source)
    assert C.fromList([1, 2, 3]) == C.fromList([3, 1, 2])  #59 (line in Coconut source)
    assert C.fromList([1, 2, 3]) != C.fromList([3, 2, 1])  #60 (line in Coconut source)



def test_circular_lists_are_functors():  #63 (line in Coconut source)
    assert C.toList(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), C.fromList([1, 2]))) == [2, 4]  #64 (line in Coconut source)
    assert C.focus(C.fromList([1, 2]).__fmap__(str)) == Just("1")  #65 (line in Coconut source)


# IMap (from brick):



def test_imap():  #71 (line in Coconut source)
    m = M.insert(10, Run(5, "b"), M.singleton(0, Run(20, "a")))  #72 (line in Coconut source)
    assert M.unsafeToAscList(m) == [  #73 (line in Coconut source)
        (0, Run(10, "a")), (10, Run(5, "b")), (15, Run(5, "a"))]  #74 (line in Coconut source)
    assert [M.lookup(k, m) for k in (-1, 0, 9, 10, 14, 15, 19, 20)] == [  #76 (line in Coconut source)
        nothing,  #77 (line in Coconut source)
        Just("a"),  #78 (line in Coconut source)
        Just("a"),  #79 (line in Coconut source)
        Just("b"),  #80 (line in Coconut source)
        Just("b"),  #81 (line in Coconut source)
        Just("a"),  #82 (line in Coconut source)
        Just("a"),  #83 (line in Coconut source)
        nothing]  #84 (line in Coconut source)
    assert M.unsafeToAscList(M.delete(5, Run(10, ()), m)) == [  #86 (line in Coconut source)
        (0, Run(5, "a")), (15, Run(5, "a"))]  #87 (line in Coconut source)
    assert M.unsafeToAscList(M.restrict(8, Run(4, ()), m)) == [  #89 (line in Coconut source)
        (8, Run(2, "a")), (10, Run(2, "b"))]  #90 (line in Coconut source)
    assert M.unsafeToAscList(M.addToKeys(3, M.singleton(1, Run(2, "x")))) == [  #92 (line in Coconut source)
        (4, Run(2, "x")),]  #93 (line in Coconut source)
    low, high = M.splitLE(11, m)  #95 (line in Coconut source)
    assert M.unsafeToAscList(low) == [(0, Run(10, "a")), (10, Run(2, "b"))]  #96 (line in Coconut source)
    assert M.unsafeToAscList(high) == [(12, Run(3, "b")), (15, Run(5, "a"))]  #97 (line in Coconut source)



def _spread(m: M.IMap[int]) -> dict[int, int]:  #100 (line in Coconut source)
    return {n: run.val for k, run in M.unsafeToAscList(m) for n in range(k, k + run.len)}  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spread)  #100 (line in Coconut source)


@do  #105 (line in Coconut source)
async def _run() -> Gen[(_coconut.typing.Tuple[int, int, int])]:  #106 (line in Coconut source)
    return pure((await choose((0, 20)), await choose((1, 8)), await choose((0, 3))))  #107 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #105 (line in Coconut source)


_runs = listOf(_run())  #110 (line in Coconut source)


def test_imap_is_like_a_map():  #113 (line in Coconut source)
    def same(xs: T.Any, ys: T.Any) -> bool:  #114 (line in Coconut source)
        as_map = lambda items: {n: v for k, w, v in items for n in range(k, k + w)}  #115 (line in Coconut source)
        as_imap = lambda items: M.fromList(((k, Run(w, v)) for k, w, v in items))  #116 (line in Coconut source)
        a, b = as_map(xs), as_map(ys)  #117 (line in Coconut source)
        together = M.intersectionWith(lambda x, y: x * 10 + y, as_imap(xs), as_imap(ys))  #118 (line in Coconut source)
        return _spread(as_imap(xs)) == a and _spread(together) == {  #119 (line in Coconut source)
            k: a[k] * 10 + b[k] for k in a.keys() & b.keys()}  #120 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #114 (line in Coconut source)


    assert isSuccess(  #123 (line in Coconut source)
        unIO(quickCheckResult(forAll(_runs, lambda xs: forAll(_runs, lambda ys: same(xs, ys))))))  #124 (line in Coconut source)


# text-zipper:



def test_zipper_moves():  #131 (line in Coconut source)
    end = Z.textZipper(["abc", "", "def"], nothing)  #132 (line in Coconut source)
    assert Z.cursorPosition(end) == (2, 3)  #133 (line in Coconut source)
    z = Z.gotoBOF(end)  #134 (line in Coconut source)
    right = Z.moveRight  #135 (line in Coconut source)
    assert Z.cursorPosition(z) == (0, 0)  #136 (line in Coconut source)
    assert ((Z.cursorPosition)((right)((right)((right)((right)(z)))))) == (1, 0)  #137 (line in Coconut source)
    assert ((Z.cursorPosition)((Z.moveDown)((Z.moveDown)((Z.gotoEOL)(z))))) == (2, 0)  #138 (line in Coconut source)
    assert ((Z.cursorPosition)((Z.gotoEOF)(z))) == (2, 3)  #139 (line in Coconut source)
    assert ((Z.currentChar)((Z.moveLeft)((Z.gotoEOF)(z)))) == Just("f")  #140 (line in Coconut source)
    assert ((Z.previousChar)((Z.gotoBOL)((Z.gotoEOF)(z)))) == nothing  #141 (line in Coconut source)
    assert ((Z.cursorPosition)((Z.moveCursor)((0, 9), z))) == (0, 0)  #142 (line in Coconut source)
    assert ((Z.cursorPosition)((Z.moveCursorClosest)((9, 9), z))) == (2, 3)  #143 (line in Coconut source)
    assert Z.lineLengths(z) == [3, 0, 3]  #144 (line in Coconut source)



def test_zipper_edits():  #147 (line in Coconut source)
    z = (Z.gotoEOL)(Z.textZipper(["hello world",], nothing))  #148 (line in Coconut source)
    assert ((Z.getText)((Z.insertChar)("!", z))) == ["hello world!",]  #149 (line in Coconut source)
    assert ((Z.getText)((Z.insertChar)("\x07", z))) == ["hello world",]  #150 (line in Coconut source)
    assert ((Z.getText)((Z.insertMany)("\nmore\ntext", z))) == [  #151 (line in Coconut source)
        "hello world", "more", "text"]  #152 (line in Coconut source)
    assert ((Z.getText)((Z.deletePrevChar)(z))) == ["hello worl",]  #154 (line in Coconut source)
    assert ((Z.getText)((Z.killToEOL)((Z.moveCursor)((0, 5), z)))) == ["hello",]  #155 (line in Coconut source)
    assert ((Z.getText)((Z.killToBOL)((Z.moveCursor)((0, 6), z)))) == ["world",]  #156 (line in Coconut source)
    split = (  #157 (line in Coconut source)
        (Z.breakLine)(  #160 (line in Coconut source)
        (Z.moveCursor)((0, 5), z)))  #159 (line in Coconut source)
    assert Z.getText(split) == ["hello", " world"]  #162 (line in Coconut source)
    assert ((Z.getText)((Z.deletePrevChar)(split))) == ["hello world",]  #163 (line in Coconut source)
    assert ((Z.getText)((Z.deleteChar)((Z.gotoEOL)((Z.moveUp)(split))))) == [  #164 (line in Coconut source)
        "hello world",]  #165 (line in Coconut source)
    assert ((Z.getText)((Z.transposeChars)(z))) == ["hello wordl",]  #167 (line in Coconut source)
    assert ((Z.getText)((Z.clearZipper)(z))) == ["",]  #168 (line in Coconut source)



def test_zipper_has_a_limit():  #171 (line in Coconut source)
    z = (Z.gotoEOF)(Z.textZipper(["a", "b"], Just(2)))  #172 (line in Coconut source)
    assert ((Z.getText)((Z.breakLine)(z))) == ["a", "b"]  #173 (line in Coconut source)
    assert Z.getLineLimit(z) == Just(2)  #174 (line in Coconut source)



def test_zipper_words():  #177 (line in Coconut source)
    z = (Z.gotoBOF)(Z.textZipper(["foo bar  baz",], nothing))  #178 (line in Coconut source)
    assert ((Z.cursorPosition)((moveWordRight)(z))) == (0, 3)  #179 (line in Coconut source)
    assert ((Z.cursorPosition)((moveWordRight)((moveWordRight)(z)))) == (0, 7)  #180 (line in Coconut source)
    assert ((Z.cursorPosition)((moveWordLeft)((Z.gotoEOL)(z)))) == (0, 9)  #181 (line in Coconut source)
    assert ((Z.getText)((deletePrevWord)((Z.gotoEOL)(z)))) == ["foo bar  ",]  #182 (line in Coconut source)
    assert ((Z.getText)((deleteWord)(z))) == [" bar  baz",]  #183 (line in Coconut source)


# word-wrap (from its documentation and tests):



def test_wrap():  #189 (line in Coconut source)
    d = defaultWrapSettings  #190 (line in Coconut source)
    assert wrapTextToLines(d, 7, "Hello, World!") == ["Hello,", "World!"]  #191 (line in Coconut source)
    assert wrapTextToLines(d, 5, "a b c d e") == ["a b c", "d e"]  #192 (line in Coconut source)
    assert wrapTextToLines(d, 5, "one\n\ntwo three") == ["one", "", "two", "three"]  #193 (line in Coconut source)
    assert wrapTextToLines(d, 3, "abcdef gh") == ["abcdef", "gh"]  #194 (line in Coconut source)
    assert wrapTextToLines(d._replace(breakLongWords=True), 3, "abcdefgh ij") == [  #195 (line in Coconut source)
        "abc", "def", "gh", "ij"]  #196 (line in Coconut source)
    assert (  #198 (line in Coconut source)
        wrapText(d._replace(preserveIndentation=True), 10, "  foo bar baz")  #199 (line in Coconut source)
        == "  foo bar\n  baz")  #200 (line in Coconut source)
    assert wrapTextToLines(d, 0, "a b") == ["a", "b"]  #202 (line in Coconut source)



def test_wrap_fills():  #205 (line in Coconut source)
    d = defaultWrapSettings  #206 (line in Coconut source)
    assert wrapTextToLines(d._replace(fillStrategy=FillIndent(2)), 7, "foo bar baz") == [  #207 (line in Coconut source)
        "foo bar", "  baz"]  #208 (line in Coconut source)
    assert wrapTextToLines(  #210 (line in Coconut source)
        d._replace(fillStrategy=FillPrefix("> "), fillScope=FillAll()), 7, "foo bar baz"  #211 (line in Coconut source)
        ) == ["> foo", "> bar", "> baz"]  #212 (line in Coconut source)


# config-ini:


_FILE = """\
# where to connect
[NETWORK]
host = example.com
port : 7878

; about whoever uses it
[LOCAL]
user = terry
[user]
name=x
[User]
name = y
"""  #230 (line in Coconut source)


@do  #233 (line in Coconut source)
async def _network() -> SectionParser[(_coconut.typing.Tuple[str, int])]:  #234 (line in Coconut source)
    host = await I.field("host")  #235 (line in Coconut source)
    port = await I.fieldDefOf("port", I.number(int), 80)  #236 (line in Coconut source)
    return pure((host, port))  #237 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_network)  #233 (line in Coconut source)


@do  #240 (line in Coconut source)
async def _config() -> IniParser[T.Any]:  #241 (line in Coconut source)
    network = await I.section("network", _network())  #242 (line in Coconut source)
    local = await I.sectionMb("LOCAL", I.fieldMb("user"))  #243 (line in Coconut source)
    other = await I.sectionMb("other", I.field("x"))  #244 (line in Coconut source)
    names = await I.sections("USER", I.field("Name"))  #245 (line in Coconut source)
    return pure((network, local, other, names))  #246 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_config)  #240 (line in Coconut source)


def test_ini():  #249 (line in Coconut source)
    assert I.parseIniFile(_FILE, _config()) == Right((  #250 (line in Coconut source)
        ("example.com", 7878), Just(Just("terry")), nothing, ["x", "y"]))  #251 (line in Coconut source)



def test_ini_errors():  #255 (line in Coconut source)
    read = lambda text, wanted: I.parseIniFile(text, I.section("S", wanted))  #256 (line in Coconut source)
    assert read("[S]\nx = 1\n", I.field("y")) == Left('Missing field "y" in section "S"')  #257 (line in Coconut source)
    assert read("[T]\n", I.field("y")) == Left('No top-level section named "S"')  #258 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        (isinstance)(  #261 (line in Coconut source)
        read("[S]\n\nx = one\n", I.fieldOf("x", I.number(int))).__bind__(const(Right(0))),  #260 (line in Coconut source)
        Left))  #261 (line in Coconut source)
    assert (isinstance)(read("[S\n", I.field("x")), Left)  #263 (line in Coconut source)



def test_ini_values():  #266 (line in Coconut source)
    s = "[s]\nyes = T\nno = n\nlist = a, b ,c\nwhat = maybe\nf = 1.5\n"  #267 (line in Coconut source)
    read = lambda wanted: I.parseIniFile(s, I.section("s", wanted))  #268 (line in Coconut source)
    assert read(I.fieldFlag("yes")) == Right(True)  #269 (line in Coconut source)
    assert read(I.fieldFlagDef("no", True)) == Right(False)  #270 (line in Coconut source)
    assert read(I.fieldFlagDef("absent", True)) == Right(True)  #271 (line in Coconut source)
    assert (isinstance)(read(I.fieldFlag("what")), Left)  #272 (line in Coconut source)
    assert read(I.fieldOf("f", I.number(float))) == Right(1.5)  #273 (line in Coconut source)
    assert read(I.fieldOf("list", _coconut_partial(I.listWithSeparator, ",", I.string))) == Right(  #274 (line in Coconut source)
        ["a", "b", "c"])  #275 (line in Coconut source)
    assert read(alt(I.field("absent"), I.field("yes"))) == Right("T")  #277 (line in Coconut source)



def test_raw_ini():  #280 (line in Coconut source)
    raw = parseRawIni(_FILE)  #281 (line in Coconut source)
    assert raw.__fmap__(printRawIni) == Right(_FILE)  #282 (line in Coconut source)
    assert raw.__fmap__(_coconut_partial(lookupInSection, "local", "USER")) == Right([" terry",])  #283 (line in Coconut source)



class _Config(_coconut.NamedTuple("_Config", [("host", 'str'), ("port", 'int'), ("user", 'Maybe[str]')])):  #286 (line in Coconut source)
    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ('host', 'port', 'user')  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        host: str  #286 (line in Coconut source)
        port: int  #286 (line in Coconut source)
        user: Maybe[str]  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port, user,) = _coconut.data_field_getters(3)  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port', 'user'))  #286 (line in Coconut source)

_spec = B.ini(_Config("localhost", 8080, nothing), [  #288 (line in Coconut source)
    B.section("NETWORK", [(_coconut_op_U3c_U2e_U3d_U3e)(  #289 (line in Coconut source)
        field("host"), B.field("host", B.string)), (_coconut_op_U3c_U2e_U3d_U3e)(  #290 (line in Coconut source)
        field("port"), B.optional(B.field("port", B.number(int))))]),  #291 (line in Coconut source)
    B.allOptional(B.section("LOCAL", [(_coconut_op_U3c_U2e_U3d_U3f_U3e)(field("user"), B.field("user", B.text)),]))])  #293 (line in Coconut source)


def test_ini_both_ways():  #297 (line in Coconut source)
    assert (  #298 (line in Coconut source)
        B.serializeIni(_spec)  #299 (line in Coconut source)
        == "[NETWORK]\nhost = localhost\nport = 8080\n[LOCAL]\n# user = \n")  #300 (line in Coconut source)
    read = B.parseIni("[network]\n# the host\nhost = example.com\n", _spec)  #302 (line in Coconut source)
    assert read.__fmap__(B.getIniValue) == Right(_Config("example.com", 8080, nothing))  #303 (line in Coconut source)
    assert (isinstance)(B.parseIni("[network]\nport = 1\n", _spec), Left)  #304 (line in Coconut source)



def test_ini_updates_keep_the_rest():  #307 (line in Coconut source)
    text = "[NETWORK]\n# the host\nhost: example.com\nport = 1\n\n[LOCAL]\nuser=me\n"  #308 (line in Coconut source)
    file = (either)(error, ident, B.parseIni(text, _spec))  #309 (line in Coconut source)
    assert B.serializeIni(file) == text  #310 (line in Coconut source)
    updated = B.updateIni(_Config("example.org", 1, Just("you")), file)  #311 (line in Coconut source)
    assert (  #312 (line in Coconut source)
        B.serializeIni(updated)  #313 (line in Coconut source)
        == "[NETWORK]\n# the host\nhost: example.org\nport = 1\n\n[LOCAL]\nuser= you\n")  #314 (line in Coconut source)
    assert B.getIniValue(updated) == _Config("example.org", 1, Just("you"))  #316 (line in Coconut source)
    gone = B.updateIni(_Config("example.org", 1, nothing), file)  #317 (line in Coconut source)
    assert "user" not in B.serializeIni(gone)  #318 (line in Coconut source)
