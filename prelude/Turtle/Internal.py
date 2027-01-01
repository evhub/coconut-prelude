#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0f15ca4

# Compiled with Coconut version 3.4.0-post_dev142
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



import os.path as _path  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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
from prelude.System.IO import readFile  #22 (line in Coconut source)
from prelude.System.IO import writeFile  #22 (line in Coconut source)
import prelude.System.FilePath as _F  #23 (line in Coconut source)


def commonPrefix(paths: _coconut.typing.Iterable[str]) -> str:  #26 (line in Coconut source)
    """
    commonPrefix :: [FilePath] -> FilePath
    """  #29 (line in Coconut source)
    _coconut_where_all_paths_0 = tuple(paths)  #31 (line in Coconut source)


    return reduce(_longest_path_prefix, _coconut_where_all_paths_0) if _coconut_where_all_paths_0 else ""  #30 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonPrefix)  #26 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _longest_path_prefix(left: str, right: str) -> str:  #34 (line in Coconut source)
    left_parts, left_exts = _split_ext(splitDirectories(left))  #35 (line in Coconut source)
    right_parts, right_exts = _split_ext(splitDirectories(right))  #36 (line in Coconut source)
    if left_parts == right_parts:  #37 (line in Coconut source)
        return joinPath(left_parts) + "".join(_longest_prefix(left_exts, right_exts))  #38 (line in Coconut source)
    return _coconut_tail_call_of(joinPath)(_longest_prefix(left_parts, right_parts))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_longest_path_prefix)  #34 (line in Coconut source)


def _longest_prefix(xs: _coconut.typing.Sequence[str], ys: _coconut.typing.Sequence[str]) -> T.List[str]:  #42 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #45 (line in Coconut source)
    else:  #43 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #43 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #43 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #43 (line in Coconut source)
                x = _coconut.unmatched  #45 (line in Coconut source)
                y = _coconut.unmatched  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #43 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #43 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #43 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #43 (line in Coconut source)
            if _coconut_match_kwargs:  #43 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
            x = _coconut_match_set_name_x  #43 (line in Coconut source)
            y = _coconut_match_set_name_y  #43 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #43 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)
            return x == y  #45 (line in Coconut source)

    return [  #45 (line in Coconut source)
        _coconut_obj[0] for _coconut_obj in  #46 (line in Coconut source)
        (takewhile)(((lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #45 (line in Coconut source)
        zip(xs, ys))]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_longest_prefix)  #42 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def stripPrefix(before: str, path: str) -> Maybe[str]:  #50 (line in Coconut source)
    """
    stripPrefix :: FilePath -> FilePath -> Maybe FilePath
    -- of whole directories, or of extensions if there's nothing else left
    """  #54 (line in Coconut source)
    before_parts, before_exts = _split_ext(splitDirectories(before))  #55 (line in Coconut source)
    parts, exts = _split_ext(splitDirectories(path))  #56 (line in Coconut source)
    _coconut_case_match_to_0 = _strip_prefix(before_parts, parts)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_sentinel  #58 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #58 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #58 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #58 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #58 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #58 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #58 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #58 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #58 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #58 (line in Coconut source)
        return _coconut_tail_call_of(_strip_prefix(before_exts, exts).__fmap__)("".join)  #59 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #60 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #60 (line in Coconut source)
                rest = _coconut.unmatched  #60 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #60 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #60 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #60 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_3[0]  #60 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_case_match_check_0:  #60 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #60 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #60 (line in Coconut source)
            return _coconut_tail_call_of(Just)(joinPath(rest) + "".join(exts))  #61 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #62 (line in Coconut source)
        return nothing  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #50 (line in Coconut source)


def _split_ext(parts: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[T.List[str], T.List[str]]):  #66 (line in Coconut source)
    """Separates the extensions of the last part."""  #67 (line in Coconut source)
    if not parts:  #68 (line in Coconut source)
        return ([], [])  #69 (line in Coconut source)
    base, exts = splitExtensions(parts[-1])  #70 (line in Coconut source)
    return ([*parts[:-1], base], ["." + ext for ext in exts])  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_ext)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def collapse(path: str) -> str:  #74 (line in Coconut source)
    """collapse :: FilePath -> FilePath"""  #75 (line in Coconut source)
    return _coconut_tail_call_of(normalise)(path)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapse)  #74 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def readTextFile(path: str) -> IO[str]:  #79 (line in Coconut source)
    """readTextFile :: FilePath -> IO Text"""  #80 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(readFile(path))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTextFile)  #79 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def writeTextFile(path: str, text: str) -> IO[(_coconut.typing.Tuple[()])]:  #84 (line in Coconut source)
    """writeTextFile :: FilePath -> Text -> IO ()"""  #85 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(writeFile(path, text))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTextFile)  #84 (line in Coconut source)


def root(path: str) -> str:  #89 (line in Coconut source)
    """root :: FilePath -> FilePath"""  #90 (line in Coconut source)
    return splitDrive(path)[0]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(root)  #89 (line in Coconut source)


def splitDirectories(path: str) -> T.List[str]:  #94 (line in Coconut source)
    """splitDirectories :: FilePath -> [FilePath] -- which keep their slashes: ["/", "usr/", "bin"]"""  #95 (line in Coconut source)
    _coconut_case_match_to_1 = splitPath(path)  #96 (line in Coconut source)
    _coconut_match_iterators_0 = _coconut_match_iterators()  #97 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #97 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #97 (line in Coconut source)
        _coconut_match_set_name_last = _coconut.unmatched  #97 (line in Coconut source)
        _coconut_match_set_name_start = _coconut.unmatched  #97 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.unmatched  #97 (line in Coconut source)
        last = _coconut.unmatched  #97 (line in Coconut source)
        start = _coconut.unmatched  #97 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #97 (line in Coconut source)
        _coconut_match_temp_5 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_1), _coconut_case_match_to_1)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_1) is not _coconut.list else _coconut_case_match_to_1  #97 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_5) >= 1:  #97 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_match_temp_5[-1]  #97 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_5[-1]  #97 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_5[:-1]  #97 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_6  #97 (line in Coconut source)
            _coconut_case_match_check_1 = True  #97 (line in Coconut source)
    if _coconut_case_match_check_1:  #97 (line in Coconut source)
        _coconut_case_match_check_1 = False  #97 (line in Coconut source)
        if not _coconut_case_match_check_1:  #97 (line in Coconut source)
            if _coconut_match_temp_4 == ".":  #97 (line in Coconut source)
                _coconut_case_match_check_1 = True  #97 (line in Coconut source)

        if not _coconut_case_match_check_1:  #97 (line in Coconut source)
            if _coconut_match_temp_4 == "..":  #97 (line in Coconut source)
                _coconut_case_match_check_1 = True  #97 (line in Coconut source)

    if _coconut_case_match_check_1:  #97 (line in Coconut source)
        last = _coconut_match_set_name_last  #97 (line in Coconut source)
        start = _coconut_match_set_name_start  #97 (line in Coconut source)
    if _coconut_case_match_check_1 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_match_iterators_0.clear()  #97 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types))):  #97 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [*start, ("." | "..") as last]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            assert last is not None  #97 (line in Coconut source)
        return [*start, last + "/"]  #98 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #99 (line in Coconut source)
        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_case_match_to_1, = _coconut_match_iterators_0.finish((0,), _coconut_case_match_to_1)  #99 (line in Coconut source)
        parts = _coconut_case_match_to_1  #99 (line in Coconut source)
        return list(parts)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitDirectories)  #94 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def parent(path: str) -> str:  #103 (line in Coconut source)
    """
    parent :: FilePath -> FilePath
    -- parent("/usr/bin") == "/usr/", parent("/usr/") == "/", and parent("a") == "./"
    """  #107 (line in Coconut source)
    drive, rest = splitDrive(path)  #108 (line in Coconut source)
    parts = splitDirectories(rest)[:-1]  #109 (line in Coconut source)
    before = drive if drive or parts[:1] in (["./",], ["../",]) else "./"  #110 (line in Coconut source)
    return _coconut_tail_call_of(_F.combine)(before, joinPath(parts))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parent)  #103 (line in Coconut source)


def directory(path: str) -> str:  #114 (line in Coconut source)
    """
    directory :: FilePath -> FilePath
    -- directory("/usr/bin") == "/usr/", and directory("/usr/") == "/usr/"
    """  #118 (line in Coconut source)
    # (a last part of .. is a directory itself)
    if path == "..":  #120 (line in Coconut source)
        return "../"  #121 (line in Coconut source)
    ends_up = _path.basename(path) == ".."  #122 (line in Coconut source)
    before = _F.takeDirectory(path[:-2] if ends_up else path)  #123 (line in Coconut source)
    return (before if before.endswith("/") else before + "/") + (  #124 (line in Coconut source)
        "../" if ends_up else "")  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(directory)  #114 (line in Coconut source)


def filename(path: str) -> str:  #129 (line in Coconut source)
    """filename :: FilePath -> FilePath"""  #130 (line in Coconut source)
    _coconut_where_name_0 = takeFileName(path)  #132 (line in Coconut source)


    return "" if _coconut_where_name_0 in (".", "..") else _coconut_where_name_0  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filename)  #129 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def dirname(path: str) -> str:  #135 (line in Coconut source)
    """dirname :: FilePath -> FilePath -- the name of the directory that it's in, or is: dirname("a/b/c") == "b" """  #136 (line in Coconut source)
    _coconut_where_parts_0 = [part for part in splitDirectories(path)[-2:] if part.endswith("/")]  #138 (line in Coconut source)


    if _coconut_where_parts_0:  #137 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_parts_0[-1].removesuffix)("/")  #137 (line in Coconut source)
    return ""  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirname)  #135 (line in Coconut source)


def basename(path: str) -> str:  #141 (line in Coconut source)
    """basename :: FilePath -> String -- filename without its extensions"""  #142 (line in Coconut source)
    _coconut_where_name_1 = filename(path)  #144 (line in Coconut source)


    return _coconut_where_name_1 if _coconut_where_name_1.startswith(".") else splitExtensions(_coconut_where_name_1)[0]  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(basename)  #141 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def absolute(path: str) -> bool:  #147 (line in Coconut source)
    """absolute :: FilePath -> Bool"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(isAbsolute)(path)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absolute)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def relative(path: str) -> bool:  #152 (line in Coconut source)
    """relative :: FilePath -> Bool"""  #153 (line in Coconut source)
    return _coconut_tail_call_of(isRelative)(path)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative)  #152 (line in Coconut source)


def extension(path: str) -> Maybe[str]:  #157 (line in Coconut source)
    """extension :: FilePath -> Maybe String -- without its dot: extension("a.txt") == Just("txt")"""  #158 (line in Coconut source)
    return splitExtension(path)[1]  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extension)  #157 (line in Coconut source)


def splitExtension(path: str) -> (_coconut.typing.Tuple[str, Maybe[str]]):  #162 (line in Coconut source)
    """splitExtension :: FilePath -> (String, Maybe String)"""  #163 (line in Coconut source)
    _coconut_where_before_0, _coconut_where_after_0 = _F.splitExtension(path)  #165 (line in Coconut source)


    return (_coconut_where_before_0, Just(_coconut_where_after_0[1:]) if _coconut_where_after_0 else nothing)  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtension)  #162 (line in Coconut source)


def splitExtensions(path: str) -> (_coconut.typing.Tuple[str, T.List[str]]):  #168 (line in Coconut source)
    """splitExtensions :: FilePath -> (String, [String])"""  #169 (line in Coconut source)
    before, after = splitExtension(path)  #170 (line in Coconut source)
    if (isinstance)(after, Just):  #171 (line in Coconut source)
        base, exts = splitExtensions(before)  #172 (line in Coconut source)
        return (base, [*exts, after.x])  #173 (line in Coconut source)
    return (before, [])  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtensions)  #168 (line in Coconut source)


__all__ = [  #177 (line in Coconut source)
    "commonPrefix",  #178 (line in Coconut source)
    "stripPrefix",  #179 (line in Coconut source)
    "collapse",  #180 (line in Coconut source)
    "readTextFile",  #181 (line in Coconut source)
    "writeTextFile",  #182 (line in Coconut source)
    "root",  #183 (line in Coconut source)
    "splitDirectories",  #184 (line in Coconut source)
    "parent",  #185 (line in Coconut source)
    "directory",  #186 (line in Coconut source)
    "filename",  #187 (line in Coconut source)
    "dirname",  #188 (line in Coconut source)
    "basename",  #189 (line in Coconut source)
    "absolute",  #190 (line in Coconut source)
    "relative",  #191 (line in Coconut source)
    "extension",  #192 (line in Coconut source)
    "splitExtension",  #193 (line in Coconut source)
    "splitExtensions"]  #194 (line in Coconut source)
