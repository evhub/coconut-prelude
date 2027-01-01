#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x49233f62

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_versions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Data.Versions, with the package's own examples."""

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



import itertools as _itertools  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.base.types import ErrorCall  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Control.Lens import over  #9 (line in Coconut source)
from prelude.Control.Lens import preview  #9 (line in Coconut source)
from prelude.Control.Lens import set  #9 (line in Coconut source)
from prelude.Control.Lens import toListOf  #9 (line in Coconut source)
from prelude.Control.Lens import view  #9 (line in Coconut source)
from prelude.Control.Lens.Each import each  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Versions")  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Data.Versions import *  # NOQA (all of it is tested)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Data.Versions import _Complex  #12 (line in Coconut source)
from prelude.Data.Versions import _General  #12 (line in Coconut source)
from prelude.Data.Versions import _Ideal  #12 (line in Coconut source)
from prelude.Data.Versions import _SemVer  #12 (line in Coconut source)
from prelude.Data.Versions import _Versioning  #12 (line in Coconut source)
from prelude.Text.Megaparsec import anySingle  #13 (line in Coconut source)
from prelude.Text.Megaparsec import lookAhead  #13 (line in Coconut source)
from prelude.Text.Megaparsec import manyTill  #13 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #13 (line in Coconut source)
from prelude.Text.Megaparsec import single  #13 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #13 (line in Coconut source)
from prelude.Text.Megaparsec.Char import digitChar  #14 (line in Coconut source)
from prelude.Text.Read import readMaybe  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.tests.helpers import raised  #17 (line in Coconut source)


_VERSIONS = """1 1.2 1.0rc0 1.0rc1 1.1rc1 1.58.0-3 44.0.2403.157-1 0.25-2 8.u51-1 21-2 7.1p1-1
    20150826-1 1:0.10.16-3 1.11.0.git.20200404-1 1.11.0+20200830-1 1:3.20 9.2.1.b-debug+lol 0:1.2.3""".split()  #21 (line in Coconut source)
_MESSES = """10.2+0.93+1-1 003.03-3 002.000-7 20.26.1_0-2 1.6.0a+2014+m872b87e73dfb-1
    1.3.00.16851-1 5.2.458699.0906-1 12.0.0-3ubuntu1~20.04.5""".split()  #23 (line in Coconut source)
_SEMVERS = """0.1.0 1.2.3 1.2.3-1 1.2.3-alpha 1.2.3-alpha.2 1.2.3+a1b2c3.1 1.2.3-alpha.2+a1b2c3.1
    2.2.1-b05 1.0.0-x-y-z.- 1.0.0-alpha+001 1.0.0+21AF26D3---117B344092BD 1.2.2-00a
    18446744073709551610.0.0""".split()  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _is_left(x: T.Any) -> bool:  #29 (line in Coconut source)
    return _coconut_tail_call_of((isinstance))(x, Left)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_left)  #29 (line in Coconut source)


@pytest.mark.parametrize(  #32 (line in Coconut source)
    "read, pretty, good, bad", [  #33 (line in Coconut source)
        (semver, prettySemVer, _SEMVERS, [  #35 (line in Coconut source)
            "1", "1.2", "a.b.c", "1.01.1", "1.2.3+a1b!2c3.1", "", "1.2.3 "]),  #36 (line in Coconut source)
        (version, prettyVer, _VERSIONS, ["", "1.2 "]),  #38 (line in Coconut source)
        (mess, prettyMess, _MESSES, ["", "1.2 "]),  #39 (line in Coconut source)
        (pvp, prettyPVP, ["0", "0.2", "0.2.0", "0.2.0.0"], ["", "clc237", "abc"]),  #40 (line in Coconut source)
        (versioning, prettyV, _SEMVERS + _VERSIONS + _MESSES, ["", "1.2 "])])  #41 (line in Coconut source)
@_coconut_lazy_annotated  #44 (line in Coconut source)
def test_reading(read: T.Any, pretty: T.Any, good: _coconut.typing.Sequence[str], bad: _coconut.typing.Sequence[str]) -> None:  #44 (line in Coconut source)
    assert [pretty(read(s).x) for s in good] == good  #45 (line in Coconut source)
    assert all(map(_coconut_base_compose(read, (_is_left, 0, False)), bad))  #46 (line in Coconut source)



@pytest.mark.parametrize(  #49 (line in Coconut source)
    "read, in_order", [  #50 (line in Coconut source)
        (semverQ, """1.0.0-alpha 1.0.0-alpha.1 1.0.0-alpha.beta 1.0.0-beta 1.0.0-beta.2
            1.0.0-beta.11 1.0.0-rc.1 1.0.0"""),  #53 (line in Coconut source)
        (pvpQ, "0 0.2 0.2.0 0.2.0.0"),  #54 (line in Coconut source)
        (versionQ, "0 0.2 0.2.0 0.2.0.0"),  #55 (line in Coconut source)
        (versionQ, "0.9.9.9 1.0.0.0 1.0.0.1 2"),  #56 (line in Coconut source)
        (versionQ, "1.0rc1 1.0 1.1 1.2-5 1.2.3-1 1:1.0 1:1.1"),  #57 (line in Coconut source)
        (messQ, """10.2+0.93+1-1 10.2+0.93+1-2 10.2+0.93+2-1 10.2+0.94+1-1 10.3+0.93+1-1
            11.2+0.93+1-1 12""")])  #59 (line in Coconut source)
@_coconut_lazy_annotated  #62 (line in Coconut source)
def test_order(read: T.Any, in_order: str) -> None:  #62 (line in Coconut source)
    versions = list(map(read, in_order.split()))  #63 (line in Coconut source)
    assert all(  #64 (line in Coconut source)
        (a < b and a <= b and b > a and b >= a and not b < a and a != b  #65 (line in Coconut source)
        for a, b in _itertools.combinations(versions, 2)))  #66 (line in Coconut source)
    assert all((v <= v and v >= v and not v < v for v in versions))  #68 (line in Coconut source)
    assert sorted(versions[::-1]) == versions  #69 (line in Coconut source)



@pytest.mark.parametrize("pair", """1.2.2r1-1 1.2.3-1
1.2.3-1 1.2.4r1-1
1.2.3-1 2+0007-1
1.2.3r1-1 2+0007-1
1.2-5 1.2.3-1
1.6.0a+2014+m872b87e73dfb-1 1.6.0-1
1.11.0.git.20200404-1 1.11.0+20200830-1
0.17.0+r8+gc41db5f1-1 0.17.0+r157+g584760cf-1
0.4.8-1 0.4.9-1
7.42.13-4 7.46.0-2
1.15.2-1 1.15.3-1
2.1.16102-2 2.1.17627-1
8.64.0.81-1 8.65.0.78-1
1.3.00.16851-1 1.3.00.25560-1
10.0.4-1 10.1.0-1
1:3.20-1 1:3.20.1-1
5.2.458699.0906-1 5.3.472687.1012-1""".splitlines())  #88 (line in Coconut source)
@_coconut_lazy_annotated  #89 (line in Coconut source)
def test_order_of_any_kinds(pair: str) -> None:  #89 (line in Coconut source)
    a, b = map(versioningQ, pair.split())  #90 (line in Coconut source)
    assert a < b and b > a and not a > b and not b <= a  #91 (line in Coconut source)



def test_kinds() -> None:  #94 (line in Coconut source)
    kinds = {  #95 (line in Coconut source)
        isIdeal: "1.2.3 1.2.3-1 1.2.3-1+1 1.2.3+1-1",  #96 (line in Coconut source)
        isGeneral: "1.2.3r1 0.25-2 1:1.2.3-1 1:3.20.1-1",  #97 (line in Coconut source)
        isComplex: "000.007-1 20.26.1_0-2"}  #98 (line in Coconut source)
    assert all(  #100 (line in Coconut source)
        (f(versioningQ(s)) == (f is kind)  #101 (line in Coconut source)
        for kind, examples in kinds.items() for s in examples.split() for f in kinds))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_kinds)  #94 (line in Coconut source)


def test_parts() -> None:  #106 (line in Coconut source)
    assert semver("2.2.1-b05") == Right(  #107 (line in Coconut source)
        SemVer(2, 2, 1, Just(Release((Alphanum("b05"),)))))  #108 (line in Coconut source)
    with_meta = semverQ("1.2.3-alpha.2+a1b2c3.1")  #110 (line in Coconut source)
    assert with_meta == semverQ("1.2.3-alpha.2") and with_meta.meta == Just("a1b2c3.1")  #111 (line in Coconut source)
    assert hash(with_meta) == hash(semverQ("1.2.3-alpha.2"))  #112 (line in Coconut source)
    m = messQ("1.6.0a+2014+m872b87e73dfb-1")  #113 (line in Coconut source)
    assert (messMajor(m), messMinor(m), messPatch(m)) == (Just(1), Just(6), nothing)  #114 (line in Coconut source)
    assert messPatchChunk(m) == Just(Alphanum("0a"))  #115 (line in Coconut source)
    assert messPatch(messQ("1.6.0+2014+m872b87e73dfb-1")) == Just(0)  #116 (line in Coconut source)
    assert messQ("r12").chunks == (MRev(12, "r12"),)  #117 (line in Coconut source)
    assert versionToPvp(versionQ("1.2.3")) == Just(pvpQ("1.2.3"))  #118 (line in Coconut source)
    assert versionToPvp(versionQ("1.e.3")) == versionToPvp(versionQ("1:1.3")) == nothing  #119 (line in Coconut source)
    assert prettyMess(versionToMess(versionQ("1:2.b-3.c"))) == "1:2.b-3.c"  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #106 (line in Coconut source)


def test_lenses() -> None:  #123 (line in Coconut source)
    assert over(patch, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), versioningQ("1.2.3")) == versioningQ("1.2.4")  #124 (line in Coconut source)
    assert over(patch, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), "1.2.3") == "1.2.4"  #125 (line in Coconut source)
    assert over(major, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), "1:2.3rc1") == "1:3.3rc1"  #126 (line in Coconut source)
    assert over(minor, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), "1.3.00_1") == "1.4.00_1"  #127 (line in Coconut source)
    assert over(minor, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), "1.b") == "1.b" and over(major, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), "?") == "?"  #128 (line in Coconut source)
    assert toListOf(_coconut_forward_compose(patch, each), ["1.2.3", "2.3.4", "3.4.5"]) == [3, 4, 5]  #129 (line in Coconut source)
    assert set(release, nothing, "1.2.3-rc1") == "1.2.3"  #130 (line in Coconut source)
    assert set(meta, Just("x"), "1.2.3") == "1.2.3+x"  #131 (line in Coconut source)
    assert preview(semantic, versioningQ("1.2.3.4-5")) == Just(semverQ("1.2.3-5"))  #132 (line in Coconut source)
    assert preview(semantic, messQ("1.2.3_4")) == Just(SemVer(1, 2, 3))  #133 (line in Coconut source)
    assert over(minor, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), pvpQ("1")) == pvpQ("1.1")  #134 (line in Coconut source)
    assert over(patch, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), pvpQ("1.2.3.4")) == pvpQ("1.2.4.4")  #135 (line in Coconut source)
    assert view(epoch, versionQ("3:1")) == Just(3)  #136 (line in Coconut source)
    assert prettyVer(set(epoch, Just(1), versionQ("2"))) == "1:2"  #137 (line in Coconut source)
    assert preview(_Ideal, versioningQ("1.2.3")) == Just(SemVer(1, 2, 3))  #138 (line in Coconut source)
    assert (  #139 (line in Coconut source)
        preview(_General, versioningQ("1.2.3"))  #140 (line in Coconut source)
        == preview(_Complex, versioningQ("1"))  #141 (line in Coconut source)
        == nothing)  #142 (line in Coconut source)
    assert preview(_Versioning, "1.2.3") == Just(Ideal(SemVer(1, 2, 3)))  #144 (line in Coconut source)
    assert over(_SemVer, const(SemVer(9, 9, 9)), "1.2") == "1.2"  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #123 (line in Coconut source)


def test_show_and_read() -> None:  #148 (line in Coconut source)
    examples = list(map(versioningQ, _SEMVERS + _VERSIONS + _MESSES))  #149 (line in Coconut source)
    assert [readMaybe(show(v), Versioning) for v in examples] == list(  #150 (line in Coconut source)
        map(Just, examples))  #151 (line in Coconut source)
    error = raised(lambda: versioningQ("!!!"))  #153 (line in Coconut source)
    assert (isinstance)(error, ErrorCall) and "versioning:1:1" in str(error)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_and_read)  #148 (line in Coconut source)


def test_in_other_text() -> None:  #157 (line in Coconut source)
    package = "linux-firmware-3.2.14-1-x86_64.pkg.tar.xz"  #158 (line in Coconut source)
    name = manyTill(anySingle, try_(single("-").__bind__(lambda _: lookAhead(digitChar))))  #159 (line in Coconut source)
    assert "".join(T.cast(T.Any, parse(name, "", package)).x) == "linux-firmware"  #160 (line in Coconut source)
    found = parse(name.__bind__(lambda _: semver_), "", package)  #161 (line in Coconut source)
    assert found == Right(SemVer(3, 2, 14, Just(Release((Alphanum("1-x86"),)))))  #162 (line in Coconut source)
    assert parse(semver_, "", "1.2.3-1 ") == Right(semverQ("1.2.3-1"))  #163 (line in Coconut source)
    assert parse(pvp_, "", "1.2.3arst") == Right(pvpQ("1.2.3"))  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_other_text)  #157 (line in Coconut source)
