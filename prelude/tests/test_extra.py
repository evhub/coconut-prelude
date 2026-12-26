#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x189a2534

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the extra package's modules (mostly the examples in its documentation)."""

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
from prelude import nothing  #5 (line in Coconut source)
from prelude import compare  #5 (line in Coconut source)
from prelude import mempty  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import _coconut_op_U21_U3f  #5 (line in Coconut source)
from prelude.Data.Monoid import Sum  #6 (line in Coconut source)
from prelude.Data.Function import on  #7 (line in Coconut source)
from prelude.Data.Foldable.Extra import sumOn_  #8 (line in Coconut source)
from prelude.Data.Foldable.Extra import productOn_  #8 (line in Coconut source)
from prelude.Data.Foldable.Extra import notNull  #8 (line in Coconut source)
from prelude.Data.Foldable.Extra import compareLength  #8 (line in Coconut source)
from prelude.Data.Foldable.Extra import allM  #8 (line in Coconut source)
from prelude.Data.IORef.Extra import newIORef  #9 (line in Coconut source)
from prelude.Data.IORef.Extra import readIORef  #9 (line in Coconut source)
from prelude.Data.IORef.Extra import writeIORef_  #9 (line in Coconut source)
import prelude.Data.List.Extra as X  #10 (line in Coconut source)
import prelude.Data.List.NonEmpty.Extra as NE  #11 (line in Coconut source)
from prelude.Data.Monoid.Extra import mwhen  #12 (line in Coconut source)
from prelude.Data.Version.Extra import Version  #13 (line in Coconut source)
from prelude.Data.Version.Extra import readVersion  #13 (line in Coconut source)
from prelude.System.Info.Extra import isWindows  #14 (line in Coconut source)
from prelude.System.Info.Extra import isMac  #14 (line in Coconut source)
from prelude.tests.helpers import raised  #15 (line in Coconut source)


is_lower: T.Any = str.islower  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)


def test_strings() -> None:  #21 (line in Coconut source)
    assert (X.lower("This"), X.upper("This"), X.trim("  hi there "), X.trimStart(" a "), X.trimEnd(" a ")) == (  #22 (line in Coconut source)
        "this", "THIS", "hi there", "a ", " a")  #23 (line in Coconut source)
    assert [X.word1(s) for s in ("", "keyword rest of string", "  keyword\n  rest of string")] == [  #25 (line in Coconut source)
        ("", ""), ("keyword", "rest of string"), ("keyword", "rest of string")]  #26 (line in Coconut source)
    assert [X.line1(s) for s in ("", "test", "test\n", "test\nrest\nmore")] == [  #28 (line in Coconut source)
        ("", ""), ("test", ""), ("test", ""), ("test", "rest\nmore")]  #29 (line in Coconut source)
    assert X.escapeHTML("<a href='x'>&\"") == "&lt;a href=&#39;x&#39;&gt;&amp;&quot;"  #31 (line in Coconut source)
    assert X.unescapeHTML(X.escapeHTML("<a href='x'>&\"")) == "<a href='x'>&\""  #32 (line in Coconut source)
    assert X.escapeJSON("\ttab\nnewline\\ é\x01") == "\\ttab\\nnewline\\\\ é\\u0001"  #33 (line in Coconut source)
    assert X.unescapeJSON(X.escapeJSON("\ttab\nnew\"line\\")) == "\ttab\nnew\"line\\"  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings)  #21 (line in Coconut source)


def test_splitting() -> None:  #37 (line in Coconut source)
    assert (X.dropEnd(3, "hello"), X.takeEnd(3, "hello"), X.dropEnd(5, "bye"), X.dropEnd(-1, "bye")) == (  #38 (line in Coconut source)
        "he", "llo", "", "bye")  #39 (line in Coconut source)
    assert (X.splitAtEnd(3, "hello"), X.splitAtEnd(3, "he"), X.takeEnd(0, [1,])) == (  #41 (line in Coconut source)
        ("he", "llo"), ("", "he"), [])  #42 (line in Coconut source)
    assert [X.breakEnd(is_lower, s) for s in ("youRE", "youre", "YOURE")] == [  #44 (line in Coconut source)
        ("you", "RE"), ("youre", ""), ("", "YOURE")]  #45 (line in Coconut source)
    assert (X.spanEnd(is_lower, "youRE"), X.takeWhileEnd((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), [1, 5, 3])) == (  #47 (line in Coconut source)
        ("youRE", ""), [5, 3])  #48 (line in Coconut source)
    assert (X.breakOn("::", "a::b::c"), X.breakOn("/", "foobar")) == (  #50 (line in Coconut source)
        ("a", "::b::c"), ("foobar", ""))  #51 (line in Coconut source)
    assert (X.breakOnEnd("::", "a::b::c"), X.breakOnEnd("/", "foobar")) == (  #53 (line in Coconut source)
        ("a::b::", "c"), ("", "foobar"))  #54 (line in Coconut source)
    assert (X.stripInfix("::", "a::b::c"), X.stripInfix("/", "foobar")) == (  #56 (line in Coconut source)
        Just(("a", "b::c")), nothing)  #57 (line in Coconut source)
    assert (X.stripInfixEnd("::", "a::b::c"), X.stripInfix([2,], [1, 2, 3])) == (  #59 (line in Coconut source)
        Just(("a::b", "c")), Just(([1,], [3,])))  #60 (line in Coconut source)
    assert (X.dropPrefix("Mr. ", "Mr. Men"), X.dropPrefix("Mr. ", "Dr. Men")) == (  #62 (line in Coconut source)
        "Men", "Dr. Men")  #63 (line in Coconut source)
    assert (X.dropSuffix("!", "Hello World!"), X.dropSuffix("!", "Hello World!!"), X.dropSuffix("!", "Hello World.")) == (  #65 (line in Coconut source)
        "Hello World", "Hello World!", "Hello World.")  #66 (line in Coconut source)
    assert X.split((_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ())), "aabbaca") == ["", "", "bb", "c", ""]  #68 (line in Coconut source)
    assert [X.replace(*args) for args in (("el", "_", "Hello Bella"), ("el", "e", "Hello"), ("", "x", "Hello"), ("", "x", ""))] == [  #69 (line in Coconut source)
        "H_lo B_la", "Helo", "xHxexlxlxox", "x"]  #70 (line in Coconut source)
    assert (X.replace([1, 2], [0,], [1, 2, 3, 1, 2]), X.replace([], [0,], [1,]), X.replace([1,], [], [1, 2])) == (  #72 (line in Coconut source)
        [0, 3, 0], [0, 1, 0], [2,])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_splitting)  #37 (line in Coconut source)


def test_lists() -> None:  #77 (line in Coconut source)
    assert (  #78 (line in Coconut source)
        (X.headDef(1, []), X.headDef(1, [2, 3]), X.lastDef(1, []), X.lastDef(1, [2, 3]))  #79 (line in Coconut source)
        == (1, 2, 1, 3))  #80 (line in Coconut source)
    assert (X.list_(1, lambda v, _: v - 2, [5, 6, 7]), X.list_(1, lambda v, _: v, [])) == (  #82 (line in Coconut source)
        3, 1)  #83 (line in Coconut source)
    assert (X.snoc("tes", "t"), X.drop1("test"), X.drop1(""), X.dropEnd1("test"), X.dropEnd1("")) == (  #85 (line in Coconut source)
        "test", "est", "", "tes", "")  #86 (line in Coconut source)
    assert (X.mconcatMap(Sum, [1, 2, 3]), X.enumerate_(bool), X.notNull([1,])) == (  #88 (line in Coconut source)
        Sum(6), [False, True], True)  #89 (line in Coconut source)
    assert X.repeatedly(_coconut_partial(X.splitAt, 3), "abcdefg") == ["abc", "def", "g"]  #91 (line in Coconut source)
    assert X.repeatedly(X.word1, "some words here") == ["some", "words", "here"]  #92 (line in Coconut source)
    assert (X.firstJust(ident, [nothing, Just(3)]), X.firstJust(ident, [nothing,])) == (  #93 (line in Coconut source)
        Just(3), nothing)  #94 (line in Coconut source)
    assert X.concatUnzip([([1,], [2, 3]), ([4, 5], [6,])]) == ([1, 4, 5], [2, 3, 6])  #96 (line in Coconut source)
    assert (X.zipFrom(2, "ab"), X.zipFrom(False, [1, 2, 3])) == (  #97 (line in Coconut source)
        [(2, "a"), (3, "b")], [(False, 1), (True, 2)])  #98 (line in Coconut source)
    assert X.zipWithLongest((_coconut_comma_op), "a", "xy") == [  #100 (line in Coconut source)
        (Just("a"), Just("x")), (nothing, Just("y"))]  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #77 (line in Coconut source)


def test_grouping() -> None:  #105 (line in Coconut source)
    words = ["test", "of", "sized", "item"]  #106 (line in Coconut source)
    assert X.groupSort([(1, "t"), (3, "t"), (2, "e"), (2, "s")]) == [  #107 (line in Coconut source)
        (1, ["t",]), (2, ["e", "s"]), (3, ["t",])]  #108 (line in Coconut source)
    assert X.groupSortOn(len, words) == [["of",], ["test", "item"], ["sized",]]  #110 (line in Coconut source)
    assert X.groupSortBy((on)(compare, len), words) == [  #111 (line in Coconut source)
        ["of",], ["test", "item"], ["sized",]]  #112 (line in Coconut source)
    assert (X.groupOn(abs, [1, -1, 2]), X.groupOnKey(abs, [1, -1, 2])) == (  #114 (line in Coconut source)
        [[1, -1], [2,]], [(1, [1, -1]), (2, [2,])])  #115 (line in Coconut source)
    assert (X.nubSort("this is a test"), X.nubSortOn(abs, [-2, 1, 2])) == (  #117 (line in Coconut source)
        " aehist", [1, -2])  #118 (line in Coconut source)
    assert (X.nubOrdOn(len, ["a", "test", "of", "this"]), X.nubOn((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ())), [1, 4, 2])) == (  #120 (line in Coconut source)
        ["a", "test", "of"], [1, 2])  #121 (line in Coconut source)
    assert X.nubOrdBy((on)(compare, len), ["a", "test", "of", "this"]) == [  #123 (line in Coconut source)
        "a", "test", "of"]  #124 (line in Coconut source)
    assert X.nubSortBy((on)(compare, len), ["a", "test", "of", "this"]) == [  #126 (line in Coconut source)
        "a", "of", "test"]  #127 (line in Coconut source)
    assert ((  #129 (line in Coconut source)
            X.maximumOn(len, ["test", "extra", "a"]),  #131 (line in Coconut source)
            X.minimumOn(len, ["test", "extra", "a"]))  #132 (line in Coconut source)
        == ("extra", "a"))  #134 (line in Coconut source)
    assert (X.sumOn_(len, ["a", "bc"]), X.productOn_(len, ["ab", "bc"])) == (3, 4)  #136 (line in Coconut source)
    assert (X.merge("ace", "bd"), X.merge([1, 3], []), X.mergeBy((on)(compare, abs), [1, -3], [2,])) == (  #137 (line in Coconut source)
        "abcde", [1, 3], [1, 2, -3])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_grouping)  #105 (line in Coconut source)


def test_properties() -> None:  #142 (line in Coconut source)
    assert [X.comparingLength(xs, ys) for xs, ys in (([1, 2, 3], [False,]), ([1, 2], "ab"), ([1,], count()))] == [  #143 (line in Coconut source)
        compare(3, 1), compare(2, 2), compare(1, 2)]  #144 (line in Coconut source)
    assert (X.disjoint([1, 2, 3], [4, 5]), X.disjoint([1, 2, 3], [4, 1]), X.disjointOrd("ab", "bc")) == (  #146 (line in Coconut source)
        True, False, False)  #147 (line in Coconut source)
    assert ([X.allSame(xs) for xs in ([1, 1, 2], [1, 1], [])], [X.anySame(xs) for xs in ([1, 2, 1], [1, 2], [])]) == (  #149 (line in Coconut source)
        [False, True, True], [True, False, False])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_properties)  #142 (line in Coconut source)


def test_leftovers() -> None:  #154 (line in Coconut source)
    assert ((  #155 (line in Coconut source)
            X.disjointOrdBy((on)(compare, (_coconut_complex_partial(_coconut.operator.mod, {1: 7}, 2, ()))), [1, 2, 3], [4, 5]),  #157 (line in Coconut source)
            X.disjointOrdBy((on)(compare, (_coconut_complex_partial(_coconut.operator.mod, {1: 7}, 2, ()))), [1, 2, 3], [4, 8]))  #158 (line in Coconut source)
        == (True, False))  #160 (line in Coconut source)
    assert X.repeatedlyNE(lambda ne: (ne.head, ne.tail[1:]), [1, 2, 3, 4, 5]) == [1, 3, 5]  #162 (line in Coconut source)
    assert (X.sum_([1, 2]), X.product_([2, 3]), X.dropWhileEnd_((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), [1, 2, 3])) == (  #163 (line in Coconut source)
        3, 6, [1,])  #164 (line in Coconut source)
    assert ((_coconut_op_U21_U3f)([1, 2], 1), (_coconut_op_U21_U3f)([1, 2], 5)) == (Just(2), nothing)  #166 (line in Coconut source)
    assert (mwhen(True, "test"), mwhen(False, "test") == mempty) == ("test", True)  #167 (line in Coconut source)
    assert (sumOn_(len, Just("abc")), productOn_((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), [1, 2]), notNull(nothing)) == (  #168 (line in Coconut source)
        3, 6, False)  #169 (line in Coconut source)
    assert compareLength(Just(1), 1) == compare(1, 1)  #171 (line in Coconut source)
    assert unIO(allM(lambda x: pure(x > 0), [1, 2]))  #172 (line in Coconut source)
    assert readVersion("1.2.3-beta") == Version([1, 2, 3], ["beta",])  #173 (line in Coconut source)
    assert raised(lambda: readVersion("1.x")) is not None  #174 (line in Coconut source)
    assert not (isWindows and isMac)  #175 (line in Coconut source)
    ref = unIO(newIORef(1))  #176 (line in Coconut source)
    unIO(writeIORef_(ref, 2))  #177 (line in Coconut source)
    assert unIO(readIORef(ref)) == 2  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_leftovers)  #154 (line in Coconut source)


def test_nonempty() -> None:  #181 (line in Coconut source)
    ne = NE.NonEmpty(1, [3, 5, 3])  #182 (line in Coconut source)
    assert (NE.snoc(ne, 1), NE.appendl(ne, [0,]), NE.appendr([0,], ne)) == (  #183 (line in Coconut source)
        NE.NonEmpty(1, [3, 5, 3, 1]),  #184 (line in Coconut source)
        NE.NonEmpty(1, [3, 5, 3, 0]),  #185 (line in Coconut source)
        NE.NonEmpty(0, [1, 3, 5, 3]))  #186 (line in Coconut source)
    assert (NE.union)(ne, NE.NonEmpty(4, [5, 3, 5, 2])) == NE.NonEmpty(1, [3, 5, 3, 4, 2])  #188 (line in Coconut source)
    assert (NE.nubOrd(ne), NE.nubOrdOn((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ())), ne), NE.nubOrdBy((on)(compare, (_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ()))), ne)) == (  #189 (line in Coconut source)
        NE.NonEmpty(1, [3, 5]), NE.NonEmpty(1), NE.NonEmpty(1))  #190 (line in Coconut source)
    assert (NE.maximum1(ne), NE.minimum1(ne), NE.maximumOn1((_coconut_minus), ne), NE.minimumOn1((_coconut_minus), ne), NE.foldl1_((_coconut.operator.add), ne)) == (  #192 (line in Coconut source)
        5, 1, 1, 5, 12)  #193 (line in Coconut source)
    assert NE.repeatedly(lambda xs: (xs.head, xs.tail[1:]), ne) == NE.NonEmpty(1, [5,])  #195 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonempty)  #181 (line in Coconut source)
