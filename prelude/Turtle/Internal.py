#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x208ff87a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Turtle/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Turtle.Internal (from the turtle package): functions of file paths, which are
those of the system-filepath package.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import os.path as _path  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.Data.List import stripPrefix as _strip_prefix  #12 (line in Coconut source)
from prelude.System.FilePath import isAbsolute  #13 (line in Coconut source)
from prelude.System.FilePath import isRelative  #13 (line in Coconut source)
from prelude.System.FilePath import joinPath  #13 (line in Coconut source)
from prelude.System.FilePath import normalise  #13 (line in Coconut source)
from prelude.System.FilePath import splitDrive  #13 (line in Coconut source)
from prelude.System.FilePath import splitPath  #13 (line in Coconut source)
from prelude.System.FilePath import takeFileName  #13 (line in Coconut source)
from prelude.System.IO import readFile  #14 (line in Coconut source)
from prelude.System.IO import writeFile  #14 (line in Coconut source)
import prelude.System.FilePath as _F  #15 (line in Coconut source)


def commonPrefix(paths: _coconut.typing.Iterable[str]) -> str:  #18 (line in Coconut source)
    """
    commonPrefix :: [FilePath] -> FilePath
    """  #21 (line in Coconut source)
    _coconut_where_all_paths_0 = tuple(paths)  #23 (line in Coconut source)


    return reduce(_longest_path_prefix, _coconut_where_all_paths_0) if _coconut_where_all_paths_0 else ""  #22 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonPrefix)  #18 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _longest_path_prefix(left: str, right: str) -> str:  #26 (line in Coconut source)
    left_parts, left_exts = _split_ext(splitDirectories(left))  #27 (line in Coconut source)
    right_parts, right_exts = _split_ext(splitDirectories(right))  #28 (line in Coconut source)
    if left_parts == right_parts:  #29 (line in Coconut source)
        return joinPath(left_parts) + "".join(_longest_prefix(left_exts, right_exts))  #30 (line in Coconut source)
    return _coconut_tail_call_of(joinPath)(_longest_prefix(left_parts, right_parts))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_longest_path_prefix)  #26 (line in Coconut source)


def _longest_prefix(xs: _coconut.typing.Sequence[str], ys: _coconut.typing.Sequence[str]) -> T.List[str]:  #34 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #35 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
            _coconut_match_check_0 = False  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #35 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #35 (line in Coconut source)
                x = _coconut_sentinel  #35 (line in Coconut source)
                y = _coconut_sentinel  #35 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
            if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #35 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #35 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[1]  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)
                y = _coconut_match_set_name_y  #35 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #35 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'list(zip(xs, ys) |> takewhile$(def ((x, y)) => x == y) |> map$(.[0]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)
            if _coconut_match_check_0 is False:  #35 (line in Coconut source)
                raise _coconut_FunctionMatchError('list(zip(xs, ys) |> takewhile$(def ((x, y)) => x == y) |> map$(.[0]))', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)
            return x == y  #35 (line in Coconut source)

    return list((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), zip(xs, ys))))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_longest_prefix)  #34 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def stripPrefix(before: str, path: str) -> Maybe[str]:  #38 (line in Coconut source)
    """
    stripPrefix :: FilePath -> FilePath -> Maybe FilePath
    -- of whole directories, or of extensions if there's nothing else left
    """  #42 (line in Coconut source)
    before_parts, before_exts = _split_ext(splitDirectories(before))  #43 (line in Coconut source)
    parts, exts = _split_ext(splitDirectories(path))  #44 (line in Coconut source)
    _coconut_case_match_to_0 = _strip_prefix(before_parts, parts)  #45 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #46 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #46 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #46 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #46 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 0):  #46 (line in Coconut source)
                _coconut_case_match_check_0 = True  #46 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #46 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just([]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
        return _coconut_tail_call_of(_strip_prefix(before_exts, exts).__fmap__)("".join)  #47 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #48 (line in Coconut source)
            rest = _coconut_sentinel  #48 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #48 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #48 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_3[0]  #48 (line in Coconut source)
                _coconut_case_match_check_0 = True  #48 (line in Coconut source)
        if _coconut_case_match_check_0:  #48 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #48 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #48 (line in Coconut source)
            return _coconut_tail_call_of(Just)(joinPath(rest) + "".join(exts))  #49 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #50 (line in Coconut source)
        return nothing  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #38 (line in Coconut source)


def _split_ext(parts: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[T.List[str], T.List[str]]):  #54 (line in Coconut source)
    """Separates the extensions of the last part."""  #55 (line in Coconut source)
    if not parts:  #56 (line in Coconut source)
        return ([], [])  #57 (line in Coconut source)
    base, exts = splitExtensions(parts[-1])  #58 (line in Coconut source)
    return ([*parts[:-1], base], ["." + ext for ext in exts])  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_ext)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def collapse(path: str) -> str:  #62 (line in Coconut source)
    """collapse :: FilePath -> FilePath"""  #63 (line in Coconut source)
    return _coconut_tail_call_of(normalise)(path)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapse)  #62 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def readTextFile(path: str) -> IO[str]:  #67 (line in Coconut source)
    """readTextFile :: FilePath -> IO Text"""  #68 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(readFile(path))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTextFile)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def writeTextFile(path: str, text: str) -> IO[(_coconut.typing.Tuple[()])]:  #72 (line in Coconut source)
    """writeTextFile :: FilePath -> Text -> IO ()"""  #73 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(writeFile(path, text))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTextFile)  #72 (line in Coconut source)


def root(path: str) -> str:  #77 (line in Coconut source)
    """root :: FilePath -> FilePath"""  #78 (line in Coconut source)
    return splitDrive(path)[0]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(root)  #77 (line in Coconut source)


def splitDirectories(path: str) -> T.List[str]:  #82 (line in Coconut source)
    """splitDirectories :: FilePath -> [FilePath] -- which keep their slashes: ["/", "usr/", "bin"]"""  #83 (line in Coconut source)
    _coconut_case_match_to_1 = splitPath(path)  #84 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #85 (line in Coconut source)
        _coconut_match_set_name_last = _coconut_sentinel  #85 (line in Coconut source)
        _coconut_match_set_name_start = _coconut_sentinel  #85 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_sentinel  #85 (line in Coconut source)
        last = _coconut_sentinel  #85 (line in Coconut source)
        start = _coconut_sentinel  #85 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable)):  #85 (line in Coconut source)
        _coconut_match_temp_5 = _coconut.list(_coconut_case_match_to_1)  #85 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_5) >= 1:  #85 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_match_temp_5[-1]  #85 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_5[-1]  #85 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_5[:-1]  #85 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_6  #85 (line in Coconut source)
            _coconut_case_match_check_1 = True  #85 (line in Coconut source)
    if _coconut_case_match_check_1:  #85 (line in Coconut source)
        _coconut_case_match_check_1 = False  #85 (line in Coconut source)
        if not _coconut_case_match_check_1:  #85 (line in Coconut source)
            if _coconut_match_temp_4 == ".":  #85 (line in Coconut source)
                _coconut_case_match_check_1 = True  #85 (line in Coconut source)

        if not _coconut_case_match_check_1:  #85 (line in Coconut source)
            if _coconut_match_temp_4 == "..":  #85 (line in Coconut source)
                _coconut_case_match_check_1 = True  #85 (line in Coconut source)


    if _coconut_case_match_check_1:  #85 (line in Coconut source)
        last = _coconut_match_set_name_last  #85 (line in Coconut source)
        start = _coconut_match_set_name_start  #85 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types))):  #85 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [*start, ("." | "..") as last]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #85 (line in Coconut source)
        return [*start, last + "/"]  #86 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #87 (line in Coconut source)
        parts = _coconut_case_match_to_1  #87 (line in Coconut source)
        return list(parts)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitDirectories)  #82 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def parent(path: str) -> str:  #91 (line in Coconut source)
    """
    parent :: FilePath -> FilePath
    -- parent("/usr/bin") == "/usr/", parent("/usr/") == "/", and parent("a") == "./"
    """  #95 (line in Coconut source)
    drive, rest = splitDrive(path)  #96 (line in Coconut source)
    parts = splitDirectories(rest)[:-1]  #97 (line in Coconut source)
    before = drive if drive or parts[:1] in (["./",], ["../",]) else "./"  #98 (line in Coconut source)
    return _coconut_tail_call_of(_F.combine)(before, joinPath(parts))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parent)  #91 (line in Coconut source)


def directory(path: str) -> str:  #102 (line in Coconut source)
    """
    directory :: FilePath -> FilePath
    -- directory("/usr/bin") == "/usr/", and directory("/usr/") == "/usr/"
    """  #106 (line in Coconut source)
# (a last part of .. is a directory itself)
    if path == "..":  #108 (line in Coconut source)
        return "../"  #109 (line in Coconut source)
    ends_up = _path.basename(path) == ".."  #110 (line in Coconut source)
    before = _F.takeDirectory(path[:-2] if ends_up else path)  #111 (line in Coconut source)
    return (before if before.endswith("/") else before + "/") + ("../" if ends_up else "")  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(directory)  #102 (line in Coconut source)


def filename(path: str) -> str:  #115 (line in Coconut source)
    """filename :: FilePath -> FilePath"""  #116 (line in Coconut source)
    _coconut_where_name_0 = takeFileName(path)  #118 (line in Coconut source)


    return "" if _coconut_where_name_0 in (".", "..") else _coconut_where_name_0  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filename)  #115 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def dirname(path: str) -> str:  #121 (line in Coconut source)
    """dirname :: FilePath -> FilePath -- the name of the directory that it's in, or is: dirname("a/b/c") == "b" """  #122 (line in Coconut source)
    _coconut_where_parts_0 = [part for part in splitDirectories(path)[-2:] if part.endswith("/")]  #124 (line in Coconut source)


    if _coconut_where_parts_0:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_parts_0[-1].removesuffix)("/")  #123 (line in Coconut source)
    return ""  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirname)  #121 (line in Coconut source)


def basename(path: str) -> str:  #127 (line in Coconut source)
    """basename :: FilePath -> String -- filename without its extensions"""  #128 (line in Coconut source)
    _coconut_where_name_1 = filename(path)  #130 (line in Coconut source)


    return _coconut_where_name_1 if _coconut_where_name_1.startswith(".") else splitExtensions(_coconut_where_name_1)[0]  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(basename)  #127 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def absolute(path: str) -> bool:  #133 (line in Coconut source)
    """absolute :: FilePath -> Bool"""  #134 (line in Coconut source)
    return _coconut_tail_call_of(isAbsolute)(path)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absolute)  #133 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def relative(path: str) -> bool:  #138 (line in Coconut source)
    """relative :: FilePath -> Bool"""  #139 (line in Coconut source)
    return _coconut_tail_call_of(isRelative)(path)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative)  #138 (line in Coconut source)


def extension(path: str) -> Maybe[str]:  #143 (line in Coconut source)
    """extension :: FilePath -> Maybe String -- without its dot: extension("a.txt") == Just("txt")"""  #144 (line in Coconut source)
    return splitExtension(path)[1]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extension)  #143 (line in Coconut source)


def splitExtension(path: str) -> (_coconut.typing.Tuple[str, Maybe[str]]):  #148 (line in Coconut source)
    """splitExtension :: FilePath -> (String, Maybe String)"""  #149 (line in Coconut source)
    _coconut_where_before_0, _coconut_where_after_0 = _F.splitExtension(path)  #151 (line in Coconut source)


    return (_coconut_where_before_0, Just(_coconut_where_after_0[1:]) if _coconut_where_after_0 else nothing)  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtension)  #148 (line in Coconut source)


def splitExtensions(path: str) -> (_coconut.typing.Tuple[str, T.List[str]]):  #154 (line in Coconut source)
    """splitExtensions :: FilePath -> (String, [String])"""  #155 (line in Coconut source)
    before, after = splitExtension(path)  #156 (line in Coconut source)
    if (isinstance)(after, Just):  #157 (line in Coconut source)
        base, exts = splitExtensions(before)  #158 (line in Coconut source)
        return (base, [*exts, after.x])  #159 (line in Coconut source)
    return (before, [])  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtensions)  #154 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "commonPrefix",  #164 (line in Coconut source)
    "stripPrefix",  #165 (line in Coconut source)
    "collapse",  #166 (line in Coconut source)
    "readTextFile",  #167 (line in Coconut source)
    "writeTextFile",  #168 (line in Coconut source)
    "root",  #169 (line in Coconut source)
    "splitDirectories",  #170 (line in Coconut source)
    "parent",  #171 (line in Coconut source)
    "directory",  #172 (line in Coconut source)
    "filename",  #173 (line in Coconut source)
    "dirname",  #174 (line in Coconut source)
    "basename",  #175 (line in Coconut source)
    "absolute",  #176 (line in Coconut source)
    "relative",  #177 (line in Coconut source)
    "extension",  #178 (line in Coconut source)
    "splitExtension",  #179 (line in Coconut source)
    "splitExtensions"]  #180 (line in Coconut source)
