#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41a3ce70

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_shake_paths.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Development.Shake's paths and file patterns, whose cases are from
the shake package's own tests.
"""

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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import unIO  #10 (line in Coconut source)
from prelude.Development.Shake.FilePath import dropDirectory1  #11 (line in Coconut source)
from prelude.Development.Shake.FilePath import makeRelativeEx  #11 (line in Coconut source)
from prelude.Development.Shake.FilePath import normaliseEx  #11 (line in Coconut source)
from prelude.Development.Shake.FilePath import replaceDirectory1  #11 (line in Coconut source)
from prelude.Development.Shake.FilePath import takeDirectory1  #11 (line in Coconut source)
from prelude.Development.Shake.FilePath import isPathSeparator  #11 (line in Coconut source)
from prelude.Development.Shake.FilePath import _coconut_op_U3c_U2f_U3e  #11 (line in Coconut source)
from prelude.Development.Shake.FilePath import _coconut_op_U3c_U2e_U3e  #11 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import Walk  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import compatible  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import extract  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import filePattern  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import simple  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import substitute  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import walk  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3f_U3d_U3d  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3c_U2f_U2f_U3e  #21 (line in Coconut source)
from prelude.tests.helpers import native  #32 (line in Coconut source)
from prelude.tests.helpers import needs_posix_paths  #32 (line in Coconut source)


matching = [  #35 (line in Coconut source)
    ("//*.c", "foo/bar/baz.c"),  #36 (line in Coconut source)
    ("**/*.c", "foo/bar/baz.c"),  #37 (line in Coconut source)
    ("*.c", "baz.c"),  #38 (line in Coconut source)
    ("//*.c", "baz.c"),  #39 (line in Coconut source)
    ("**/*.c", "baz.c"),  #40 (line in Coconut source)
    ("test.c", "test.c"),  #41 (line in Coconut source)
    ("foo//bar", "foo/bar"),  #42 (line in Coconut source)
    ("foo/**/bar", "foo/bar"),  #43 (line in Coconut source)
    ("//*", "/bar"),  #44 (line in Coconut source)
    ("/bob//foo", "/bob/this/test/foo"),  #45 (line in Coconut source)
    ("/bob/**/foo", "/bob/this/test/foo"),  #46 (line in Coconut source)
    ("bob//foo/", "bob/this/test/foo/"),  #47 (line in Coconut source)
    ("bob/**/foo/", "bob/this/test/foo/"),  #48 (line in Coconut source)
    ("a//", "a"),  #49 (line in Coconut source)
    ("a/**", "a"),  #50 (line in Coconut source)
    ("/a//", "/a"),  #51 (line in Coconut source)
    ("/a/**", "/a"),  #52 (line in Coconut source)
    ("///a//", "/a"),  #53 (line in Coconut source)
    ("///", "/"),  #54 (line in Coconut source)
    ("/**", "/"),  #55 (line in Coconut source)
    ("///", "a/"),  #56 (line in Coconut source)
    ("**/", "a/"),  #57 (line in Coconut source)
    ("////", ""),  #58 (line in Coconut source)
    ("**/**", ""),  #59 (line in Coconut source)
    ("x///y", "x/y"),  #60 (line in Coconut source)
    ("x/**/y", "x/y"),  #61 (line in Coconut source)
    ("x///", "x/"),  #62 (line in Coconut source)
    ("x/**/", "x/"),  #63 (line in Coconut source)
    ("x///", "x/foo/"),  #64 (line in Coconut source)
    ("x/**/", "x/foo/"),  #65 (line in Coconut source)
    ("x///", "x/foo/bar/"),  #66 (line in Coconut source)
    ("x/**/", "x/foo/bar/"),  #67 (line in Coconut source)
    ("x///y", "x/z/y"),  #68 (line in Coconut source)
    ("x/**/*/y", "x/z/y"),  #69 (line in Coconut source)
    ("", ""),  #70 (line in Coconut source)
    ("*/*", "x/y"),  #71 (line in Coconut source)
    ("//*", "x"),  #72 (line in Coconut source)
    ("**/*", "x"),  #73 (line in Coconut source)
    ("//*", ""),  #74 (line in Coconut source)
    ("**/*", ""),  #75 (line in Coconut source)
    ("*//", "x"),  #76 (line in Coconut source)
    ("*/**", "x"),  #77 (line in Coconut source)
    ("*//", ""),  #78 (line in Coconut source)
    ("*/**", ""),  #79 (line in Coconut source)
    ("*//*", "x/y"),  #80 (line in Coconut source)
    ("*/**/*", "x/y"),  #81 (line in Coconut source)
    ("//*/", "/"),  #82 (line in Coconut source)
    ("*/////", "/"),  #83 (line in Coconut source)
    ("*/**/**/", "/"),  #84 (line in Coconut source)
    ("**", "x/"),  #85 (line in Coconut source)
    ("./file", "file"),  #86 (line in Coconut source)
    ("foo/./bar", "foo/bar"),  #87 (line in Coconut source)
    ("foo/./bar", "foo/./bar")]  #88 (line in Coconut source)

not_matching = [  #91 (line in Coconut source)
    ("*.c", "foor/bar.c"),  #92 (line in Coconut source)
    ("*/*.c", "foo/bar/baz.c"),  #93 (line in Coconut source)
    ("foo//bar", "foobar"),  #94 (line in Coconut source)
    ("foo/**/bar", "foobar"),  #95 (line in Coconut source)
    ("foo//bar", "foobar/bar"), ("foo/**/bar", "foobar/bar"), ("foo//bar", "foo/foobar"),  #96 (line in Coconut source)
    ("foo/**/bar", "foo/foobar"), ("**/*", "/bar"), ("/bob//foo", "bob/this/test/foo"),  #97 (line in Coconut source)
    ("/bob/**/foo", "bob/this/test/foo"),  #98 (line in Coconut source)
    ("bob//foo/", "bob/this/test/foo"),  #99 (line in Coconut source)
    ("bob/**/foo/", "bob/this/test/foo"),  #100 (line in Coconut source)
    ("**/a/**", "/a"),  #101 (line in Coconut source)
    ("///", ""),  #102 (line in Coconut source)
    ("x///", "x"),  #103 (line in Coconut source)
    ("x/**/", "x"),  #104 (line in Coconut source)
    ("x///", "x/foo/bar"),  #105 (line in Coconut source)
    ("x/**/", "x/foo/bar"),  #106 (line in Coconut source)
    ("", "y"),  #107 (line in Coconut source)
    ("", "/"),  #108 (line in Coconut source)
    ("*/*", "x"),  #109 (line in Coconut source)
    ("*//*", ""),  #110 (line in Coconut source)
    ("*/**/*", ""),  #111 (line in Coconut source)
    ("*//*", "x"),  #112 (line in Coconut source)
    ("*/**/*", "x"),  #113 (line in Coconut source)
    ("*//*//*", "x/y"),  #114 (line in Coconut source)
    ("*/**/*/**/*", "x/y"),  #115 (line in Coconut source)
    ("**/*/", "/"),  #116 (line in Coconut source)
    ("b*b*b*//", "bb"),  #117 (line in Coconut source)
    ("b*b*b*/**", "bb"),  #118 (line in Coconut source)
    ("**", "/"), ("**/x", "/x"), ("foo/./bar", "foo/bob")]  #119 (line in Coconut source)

normalised = [  #122 (line in Coconut source)
    ("", "."),  #123 (line in Coconut source)
    (".", "."),  #124 (line in Coconut source)
    ("/", "/"),  #125 (line in Coconut source)
    ("./", "./"),  #126 (line in Coconut source)
    ("/.", "/."),  #127 (line in Coconut source)
    ("/./", "/"),  #128 (line in Coconut source)
    ("a/.", "a"),  #129 (line in Coconut source)
    ("./a", "a"),  #130 (line in Coconut source)
    ("./a/.", "a"),  #131 (line in Coconut source)
    ("./a/./", "a/"),  #132 (line in Coconut source)
    ("a/..", "."),  #133 (line in Coconut source)
    ("a/./..", "."),  #134 (line in Coconut source)
    ("a/../", "./"),  #135 (line in Coconut source)
    ("/a/../", "/"),  #136 (line in Coconut source)
    ("/a/./../", "/"), ("../a", "../a"), ("/../a/", "/../a/"),  #137 (line in Coconut source)
    ("neil//./test/moo/../bar/bob/../foo", "neil/test/bar/foo"),  #138 (line in Coconut source)
    ("bar/foo", "bar/foo"),  #139 (line in Coconut source)
    ("bar/foo/", "bar/foo/"),  #140 (line in Coconut source)
    ("../../foo", "../../foo"), ("foo/../..///", "../"), ("foo/bar/../../neil", "neil"),  #141 (line in Coconut source)
    ("foo/../bar/../neil", "neil"), ("/foo/bar", "/foo/bar")]  #142 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def walker(pattern: str, path: str) -> bool:  #146 (line in Coconut source)
    """Whether path is one of the files that walking finds."""  #147 (line in Coconut source)

    @_coconut_tco  #149 (line in Coconut source)
    def go(parts: T.List[str], w: Walk) -> bool:  #149 (line in Coconut source)
        while True:  #149 (line in Coconut source)
            _coconut_case_match_to_0 = parts  #150 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #150 (line in Coconut source)
            if not TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #150 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #150 (line in Coconut source)
                if TYPE_CHECKING:  #150 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #150 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #150 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #150 (line in Coconut source)
                    rest = _coconut.unmatched  #150 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1) and (_coconut_case_match_to_0[0] == "."):  #150 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0)[1:]  #150 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0  #150 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #150 (line in Coconut source)
                if _coconut_case_match_check_0:  #150 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #150 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #150 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["."] + rest\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
                try:  #150 (line in Coconut source)
                    _coconut_tre_check_0 = go is _coconut_recursive_func_0  #150 (line in Coconut source)
                except _coconut.NameError:  #150 (line in Coconut source)
                    _coconut_tre_check_0 = False  #150 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #150 (line in Coconut source)
                    (parts, w,) = (rest, w,)  #150 (line in Coconut source)
                    continue  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    return _coconut_tail_call_of(go)(rest, w)  #150 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #151 (line in Coconut source)
                    if TYPE_CHECKING:  #151 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #151 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut.unmatched  #151 (line in Coconut source)
                        name = _coconut.unmatched  #151 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #151 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_case_match_to_0[0]  #151 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #151 (line in Coconut source)
                    if _coconut_case_match_check_0:  #151 (line in Coconut source)
                        name = _coconut_match_set_name_name  #151 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #151 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [name]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                    return name in w.matching([name,])[0]  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #152 (line in Coconut source)
                    if TYPE_CHECKING:  #152 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #152 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut.unmatched  #152 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut.unmatched  #152 (line in Coconut source)
                        name = _coconut.unmatched  #152 (line in Coconut source)
                        rest = _coconut.unmatched  #152 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #152 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_case_match_to_0[0]  #152 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.list(_coconut_case_match_to_0)[1:]  #152 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1  #152 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #152 (line in Coconut source)
                    if _coconut_case_match_check_0:  #152 (line in Coconut source)
                        name = _coconut_match_set_name_name  #152 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #152 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #152 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [name] + rest\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
                    return any((go(rest, inside) for _, inside in w.matching([name,])[1]))  #152 (line in Coconut source)
            return False  #153 (line in Coconut source)
            return None  #149 (line in Coconut source)

    _coconut_recursive_func_0 = go  #149 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "str": lambda: str, "Walk": lambda: Walk, "bool": lambda: bool})  #149 (line in Coconut source)


    if pattern[:2] == "**" and pattern[2:3] in ("", "/") and path.startswith("/"):  #155 (line in Coconut source)
        return False  #156 (line in Coconut source)
    return _coconut_tail_call_of(go)(path.split("/"), walk([pattern,])[1])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walker)  #146 (line in Coconut source)


def test_patterns() -> None:  #160 (line in Coconut source)
    assert [case for case in matching if not ((_coconut_op_U3f_U3d_U3d)(case[0], case[1]))] == []  #161 (line in Coconut source)
    assert [case for case in not_matching if (_coconut_op_U3f_U3d_U3d)(case[0], case[1])] == []  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_patterns)  #160 (line in Coconut source)


def test_walk() -> None:  #165 (line in Coconut source)
    assert [case for case in matching if not walker(*case)] == []  #166 (line in Coconut source)
    assert [case for case in not_matching if walker(*case)] == []  #167 (line in Coconut source)
    assert [walk(patterns)[0] for patterns in ([], ["*.xml",], ["//",], ["**",], ["",])] == [  #168 (line in Coconut source)
        False, False, True, True, True]  #169 (line in Coconut source)
    # the names are known until there's a *
    assert [walk(patterns)[1].names for patterns in (["*.xml",], ["foo//*.xml",], ["a", "b/c"], ["*/bar",])] == [  #172 (line in Coconut source)
        None, ["foo",], ["a", "b"], None]  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_walk)  #165 (line in Coconut source)


def test_extract() -> None:  #177 (line in Coconut source)
    def norm(path: str) -> T.List[str]:  #178 (line in Coconut source)
        return [part for part in path.split("/") if part != "."]  #179 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm, None, lambda: {"str": lambda: str, "T": lambda: T})  #178 (line in Coconut source)


    changed = [  #182 (line in Coconut source)
        (pattern, path) for pattern, path in matching  #183 (line in Coconut source)
        if norm(substitute(extract(pattern, path), pattern)) != norm(path)]  #184 (line in Coconut source)
    assert changed == []  #186 (line in Coconut source)
    assert filePattern("**/*.c", "test.txt") == nothing  #187 (line in Coconut source)
    assert filePattern("**/*.c", "bar/baz/foo.c") == Just(["bar/baz/", "foo"])  #188 (line in Coconut source)
    assert extract("//*a.txt", "foo/bar/testa.txt") == ["foo/bar/", "test"]  #189 (line in Coconut source)
    assert extract("**/*a.txt", "foo/bar/testa.txt") == ["foo/bar/", "test"]  #190 (line in Coconut source)
    assert extract("//*a.txt", "testa.txt") == ["", "test"]  #191 (line in Coconut source)
    assert extract("**/*a.txt", "testa.txt") == ["", "test"]  #192 (line in Coconut source)
    assert extract("//a.txt", "a.txt") == ["",]  #193 (line in Coconut source)
    assert extract("**/a.txt", "a.txt") == ["",]  #194 (line in Coconut source)
    assert extract("//a.txt", "/a.txt") == ["/",]  #195 (line in Coconut source)
    assert extract("a//b", "a/b") == ["",]  #196 (line in Coconut source)
    assert extract("a/**/b", "a/b") == ["",]  #197 (line in Coconut source)
    assert extract("a//b", "a/x/b") == ["x/",]  #198 (line in Coconut source)
    assert extract("a/**/b", "a/x/b") == ["x/",]  #199 (line in Coconut source)
    assert extract("a//b", "a/x/y/b") == ["x/y/",]  #200 (line in Coconut source)
    assert extract("a/**/b", "a/x/y/b") == ["x/y/",]  #201 (line in Coconut source)
    assert extract("a///b", "a/x/y/b") == ["x/y/",]  #202 (line in Coconut source)
    assert extract("a/**/**/b", "a/x/y/b") == ["", "x/y/"]  #203 (line in Coconut source)
    assert extract("//*a*.txt", "testada.txt") == ["", "test", "da"]  #204 (line in Coconut source)
    assert extract("**/*a*.txt", "testada.txt") == ["", "test", "da"]  #205 (line in Coconut source)
    assert substitute(["", "test", "da"], "//*a*.txt") == "testada.txt"  #206 (line in Coconut source)
    assert substitute(["foo/bar/", "test"], "**/*a.txt") == "foo/bar/testa.txt"  #207 (line in Coconut source)
    with pytest.raises(Exception, match="does not match"):  #208 (line in Coconut source)
        extract("*.c", "main.h")  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extract)  #177 (line in Coconut source)


def test_kinds_of_patterns() -> None:  #212 (line in Coconut source)
    assert list(map(simple, ["a*b", "a//b", "a/**/b", "/a/b/cccc_", "a///b"])) == [  #213 (line in Coconut source)
        False, False, False, True, False]  #214 (line in Coconut source)
    assert compatible([]) and compatible(["//*a.txt", "foo/**/a*.txt"])  #216 (line in Coconut source)
    assert not compatible(["//*a.txt", "foo//a*.*txt"])  #217 (line in Coconut source)
    assert ((_coconut_op_U3c_U2f_U2f_U3e)("a", "/b/c"), (_coconut_op_U3c_U2e_U3e)((_coconut_op_U3c_U2f_U2f_U3e)((_coconut_op_U3c_U2f_U3e)("a", "b"), "*"), "exe")) == (  #218 (line in Coconut source)
        "a//b/c", native("a/b") + "//*.exe")  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_kinds_of_patterns)  #212 (line in Coconut source)


@needs_posix_paths  #223 (line in Coconut source)
@_coconut_lazy_annotated  #224 (line in Coconut source)
def test_paths(tmp_path) -> None:  #224 (line in Coconut source)
    assert [(path, normaliseEx(path)) for path, _ in normalised] == normalised  #225 (line in Coconut source)
    assert list(map(dropDirectory1, ["aaa/bbb", "aaa/", "aaa", ""])) == [  #226 (line in Coconut source)
        "bbb", "", "", ""]  #227 (line in Coconut source)
    assert list(map(takeDirectory1, ["aaa/bbb", "aaa/", "aaa"])) == ["aaa",] * 3  #229 (line in Coconut source)
    assert (  #230 (line in Coconut source)
        replaceDirectory1("root/foo/bar/file.ext", "directory")  #231 (line in Coconut source)
        == "directory/foo/bar/file.ext")  #232 (line in Coconut source)
    assert isPathSeparator("/")  #234 (line in Coconut source)
    root = str(tmp_path)  #235 (line in Coconut source)
    assert unIO(makeRelativeEx(root, root + "/a/b")) == Just("a/b")  #236 (line in Coconut source)
    assert unIO(makeRelativeEx(root + "/a/b", root + "/c")) == Just("../../c")  #237 (line in Coconut source)
