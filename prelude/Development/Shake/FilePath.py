#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x75e725ea

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Development/Shake/FilePath.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.FilePath: System.FilePath, and a few more functions that
build systems use.

    dropDirectory1("obj/src/main.c") == "src/main.c"
    normaliseEx("obj//../src/./main.c") == "src/main.c"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import os as _os  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.System.Directory import canonicalizePath  #15 (line in Coconut source)
from prelude.System.FilePath import *  # NOQA (re-exported)  #16 (line in Coconut source)
import prelude.System.FilePath as _FilePath  #17 (line in Coconut source)
from prelude.System.FilePath import isPathSeparator  #18 (line in Coconut source)
from prelude.System.FilePath import isRelative  #18 (line in Coconut source)
from prelude.System.FilePath import makeRelative  #18 (line in Coconut source)
from prelude.System.FilePath import takeDrive  #18 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #18 (line in Coconut source)


# On Windows, Shake's functions take and give paths with either separator:

_on_windows: bool = _os.name == "nt"  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def toNative(path: str) -> str:  #26 (line in Coconut source)
    """
    toNative :: FilePath -> FilePath
    -- with the system's own separators
    """  #30 (line in Coconut source)
    if _on_windows:  #31 (line in Coconut source)
        return _coconut_tail_call_of(path.replace)("/", "\\")  #31 (line in Coconut source)
    return path  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNative)  #26 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def toStandard(path: str) -> str:  #34 (line in Coconut source)
    """
    toStandard :: FilePath -> FilePath
    -- with / as the separator
    """  #38 (line in Coconut source)
    if _on_windows:  #39 (line in Coconut source)
        return _coconut_tail_call_of(path.replace)("\\", "/")  #39 (line in Coconut source)
    return path  #39 (line in Coconut source)


#: exe :: String
#: -- the extension of an executable
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toStandard)  #34 (line in Coconut source)


exe: str = "exe" if _on_windows else ""  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _past_first(path: str) -> int:  #47 (line in Coconut source)
# (where the first separator is)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(isPathSeparator(c)) for [_coconut_wildcard, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        @_coconut_tco  #49 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #49 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
            _coconut_match_check_0 = False  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #49 (line in Coconut source)
                c = _coconut_sentinel  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #49 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #49 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_0[1]  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                c = _coconut_match_set_name_c  #49 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #49 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'path |> enumerate |> filter$((def ((_, c)) => isPathSeparator(c))) |> map$(.[0]) |> next$(?, len(path))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)
            if _coconut_match_check_0 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('path |> enumerate |> filter$((def ((_, c)) => isPathSeparator(c))) |> map$(.[0]) |> next$(?, len(path))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
            return _coconut_tail_call_of(isPathSeparator)(c)  #49 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: len(path)}, 2, ())))((map)(_coconut.operator.itemgetter((0)), (filter)((((lambda _coconut_lambda_arg_0: ([(isPathSeparator(c)) for [_coconut_wildcard, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (enumerate)(path))))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_past_first)  #47 (line in Coconut source)


def takeDirectory1(path: str) -> str:  #52 (line in Coconut source)
    """
    takeDirectory1 :: FilePath -> FilePath
    -- "obj/src/main.c" gives "obj"
    """  #56 (line in Coconut source)
    return path[:_past_first(path)]  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDirectory1)  #52 (line in Coconut source)


def dropDirectory1(path: str) -> str:  #60 (line in Coconut source)
    """
    dropDirectory1 :: FilePath -> FilePath
    -- "obj/src/main.c" gives "src/main.c"
    """  #64 (line in Coconut source)
    return path[_past_first(path) + 1:]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDirectory1)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def replaceDirectory1(path: str, directory: str) -> str:  #68 (line in Coconut source)
    """
    replaceDirectory1 :: FilePath -> String -> FilePath
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2f_U3e))(directory, dropDirectory1(path))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceDirectory1)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def makeRelativeEx(root: str, path: str) -> IO[Maybe[str]]:  #75 (line in Coconut source)
    """
    makeRelativeEx :: FilePath -> FilePath -> IO (Maybe FilePath)
    -- makeRelative, but it uses .. for a path outside of root; Nothing if
    --  they're on different drives
    """  #80 (line in Coconut source)
    _coconut_where_relative_0 = makeRelative(root, path)  #86 (line in Coconut source)


    if isRelative(_coconut_where_relative_0):  #81 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just(_coconut_where_relative_0))  #81 (line in Coconut source)
    return _coconut_tail_call_of((bind))(canonicalizePath(root),  #81 (line in Coconut source)
        (lambda a: (bind)(canonicalizePath(path),  #82 (line in Coconut source)
            (lambda b: pure(Just(_os.path.relpath(b, a)) if takeDrive(a) == takeDrive(b) else nothing)))))  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelativeEx)  #75 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def _simplify(done: T.Tuple[str, ...], part: str) -> T.Tuple[str, ...]:  #89 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('0 done, part', {"done": 'T.Tuple[str, ...]', "part": 'str', "return": 'T.Tuple[str, ...]'})  #90 (line in Coconut source)
    def _simplify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #89 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_sentinel  #91 (line in Coconut source)
                _coconut_match_set_name_init = _coconut_sentinel  #91 (line in Coconut source)
                last = _coconut_sentinel  #91 (line in Coconut source)
                init = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                if ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable))) and (_coconut_match_args[1] == ".."):  #91 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_args[0])  #91 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_1) >= 1:  #91 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_1[-1]  #91 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[:-1]  #91 (line in Coconut source)
                        _coconut_match_set_name_init = _coconut_match_temp_2  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                last = _coconut_match_set_name_last  #91 (line in Coconut source)
                init = _coconut_match_set_name_init  #91 (line in Coconut source)
                if last != "..":  #91 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #91 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _simplify:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)

                    return _coconut_tail_call_of(tuple)(init)  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut_match_check_1 = False  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #92 (line in Coconut source)
                done = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                if _coconut_match_args[1] == "":  #92 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                done = _coconut_match_set_name_done  #92 (line in Coconut source)

                return done  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #93 (line in Coconut source)
                done = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                if _coconut_match_args[1] == ".":  #93 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                done = _coconut_match_set_name_done  #93 (line in Coconut source)

                return done  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #94 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_sentinel  #94 (line in Coconut source)
                done = _coconut_sentinel  #94 (line in Coconut source)
                part = _coconut_sentinel  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #94 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #94 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_3  #94 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_4  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                done = _coconut_match_set_name_done  #94 (line in Coconut source)
                part = _coconut_match_set_name_part  #94 (line in Coconut source)

                return (*done, part)  #94 (line in Coconut source)



        if _coconut_match_check_1 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _simplify:', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




@_coconut_tco  #97 (line in Coconut source)
def normaliseEx(path: str) -> str:  #97 (line in Coconut source)
    """
    normaliseEx :: FilePath -> FilePath
    -- without empty parts, ., or .. after a directory (which can change what
    --  a path means if the directory is a link)
    """  #102 (line in Coconut source)
    _coconut_where_standard_0 = toStandard(path)  #110 (line in Coconut source)
    _coconut_where_drive_0 = "/" if _on_windows and _coconut_where_standard_0.startswith("//") else ""  #111 (line in Coconut source)
    _coconut_where_rooted_0 = _coconut_where_standard_0.startswith("/")  #112 (line in Coconut source)
    _coconut_where_trailing_0 = _coconut_where_standard_0.endswith("/")  #113 (line in Coconut source)
    _coconut_where_parts_0: T.Tuple[str, ...] = (reduce)(_simplify, _coconut_where_standard_0.split("/"), ())  #114 (line in Coconut source)


    return _coconut_tail_call_of(toNative)(_coconut_where_drive_0 + (  #103 (line in Coconut source)
        ("/" if _coconut_where_rooted_0 else "") + "/".join(_coconut_where_parts_0) + ("/" if _coconut_where_trailing_0 else "") if  #104 (line in Coconut source)
        _coconut_where_parts_0 else "/" if _coconut_where_rooted_0 and  #105 (line in Coconut source)
        _coconut_where_trailing_0 else "/." if  #106 (line in Coconut source)
        _coconut_where_rooted_0 else "./" if  #107 (line in Coconut source)
        _coconut_where_trailing_0 else "."))  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normaliseEx)  #97 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    *_FilePath.__all__,  #118 (line in Coconut source)
    "toNative",  #119 (line in Coconut source)
    "toStandard",  #120 (line in Coconut source)
    "exe",  #121 (line in Coconut source)
    "takeDirectory1",  #122 (line in Coconut source)
    "dropDirectory1",  #123 (line in Coconut source)
    "replaceDirectory1",  #124 (line in Coconut source)
    "makeRelativeEx",  #125 (line in Coconut source)
    "normaliseEx"]  #126 (line in Coconut source)
