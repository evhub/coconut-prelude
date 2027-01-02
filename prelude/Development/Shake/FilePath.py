#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e4ec8ab

# Compiled with Coconut version 3.4.0-post_dev144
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import os as _os  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.System.Directory import canonicalizePath  #15 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.FilePath")  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.System.FilePath import *  # NOQA (re-exported)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #16 (line in Coconut source)
import prelude.System.FilePath as _FilePath  #17 (line in Coconut source)
from prelude.System.FilePath import isPathSeparator  #18 (line in Coconut source)
from prelude.System.FilePath import isRelative  #18 (line in Coconut source)
from prelude.System.FilePath import makeRelative  #18 (line in Coconut source)
from prelude.System.FilePath import takeDrive  #18 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #18 (line in Coconut source)


# On Windows, Shake's functions take and give paths with either separator:

_on_windows: bool = _os.name == "nt"  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def toNative(path: str) -> str:  #32 (line in Coconut source)
    """
    toNative :: FilePath -> FilePath
    -- with the system's own separators
    """  #36 (line in Coconut source)
    if _on_windows:  #37 (line in Coconut source)
        return _coconut_tail_call_of(path.replace)("/", "\\")  #37 (line in Coconut source)
    return path  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNative)  #32 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def toStandard(path: str) -> str:  #40 (line in Coconut source)
    """
    toStandard :: FilePath -> FilePath
    -- with / as the separator
    """  #44 (line in Coconut source)
    if _on_windows:  #45 (line in Coconut source)
        return _coconut_tail_call_of(path.replace)("\\", "/")  #45 (line in Coconut source)
    return path  #45 (line in Coconut source)


#: exe :: String
#: -- the extension of an executable
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toStandard)  #40 (line in Coconut source)


exe: str = "exe" if _on_windows else ""  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _past_first(path: str) -> int:  #53 (line in Coconut source)
    # (where the first separator is)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(isPathSeparator(c)) for [_coconut_wildcard, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
    else:  #55 (line in Coconut source)
        @_coconut_tco  #55 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #55 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #55 (line in Coconut source)
                c = _coconut.unmatched  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, c))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, c))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_0[1]  #55 (line in Coconut source)
            if _coconut_match_kwargs:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, c))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            c = _coconut_match_set_name_c  #55 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #55 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
            return _coconut_tail_call_of(isPathSeparator)(c)  #58 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: len(path)}, 2, ())))(  #60 (line in Coconut source)
        (map)(_coconut.operator.itemgetter((0)),  #59 (line in Coconut source)
        (filter)((((lambda _coconut_lambda_arg_0: ([(isPathSeparator(c)) for [_coconut_wildcard, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (enumerate)  #58 (line in Coconut source)
        (path))))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_past_first)  #53 (line in Coconut source)


def takeDirectory1(path: str) -> str:  #64 (line in Coconut source)
    """
    takeDirectory1 :: FilePath -> FilePath
    -- "obj/src/main.c" gives "obj"
    """  #68 (line in Coconut source)
    return path[:_past_first(path)]  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDirectory1)  #64 (line in Coconut source)


def dropDirectory1(path: str) -> str:  #72 (line in Coconut source)
    """
    dropDirectory1 :: FilePath -> FilePath
    -- "obj/src/main.c" gives "src/main.c"
    """  #76 (line in Coconut source)
    return path[_past_first(path) + 1:]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDirectory1)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def replaceDirectory1(path: str, directory: str) -> str:  #80 (line in Coconut source)
    """
    replaceDirectory1 :: FilePath -> String -> FilePath
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2f_U3e))(directory, dropDirectory1(path))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceDirectory1)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def makeRelativeEx(root: str, path: str) -> IO[Maybe[str]]:  #87 (line in Coconut source)
    """
    makeRelativeEx :: FilePath -> FilePath -> IO (Maybe FilePath)
    -- makeRelative, but it uses .. for a path outside of root; Nothing if
    --  they're on different drives
    """  #92 (line in Coconut source)
    _coconut_where_relative_0 = makeRelative(root, path)  #100 (line in Coconut source)


    if isRelative(_coconut_where_relative_0):  #93 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just(_coconut_where_relative_0))  #93 (line in Coconut source)
    return _coconut_tail_call_of((bind))(canonicalizePath(root),  #93 (line in Coconut source)
        (lambda a: (bind)(canonicalizePath(path),  #94 (line in Coconut source)
            (lambda b: pure(  #95 (line in Coconut source)
                Just(_os.path.relpath(b, a)) if takeDrive(a) == takeDrive(b) else nothing)))))  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelativeEx)  #87 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _simplify(done: T.Tuple[str, ...], part: str) -> T.Tuple[str, ...]:  #103 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((done,)))  #105 (line in Coconut source)
        _coconut_case_item_0 = done  #105 (line in Coconut source)
        if part == ".." and _coconut.bool():  #105 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #105 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #105 (line in Coconut source)
            last = _coconut_case_item_0[-1]  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)
            init = _coconut.list(_coconut_case_item_0)[0:-1]  #105 (line in Coconut source)
            if last != "..":  #105 (line in Coconut source)
                return tuple(init)  #105 (line in Coconut source)
        if part == "":  #106 (line in Coconut source)
            return done  #106 (line in Coconut source)
        if part == ".":  #107 (line in Coconut source)
            return done  #107 (line in Coconut source)
        return (*done, part)  #108 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('0 done, part', {"done": 'T.Tuple[str, ...]', "part": 'str', "return": 'T.Tuple[str, ...]'})  #103 (line in Coconut source)
    def _simplify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #103 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 2:  #105 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0))) and (_coconut_match_args[1] == ".."):  #105 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #105 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_1) >= 1:  #105 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_1[-1]  #105 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[:-1]  #105 (line in Coconut source)
                        _coconut_match_set_name_init = _coconut_match_temp_2  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                last = _coconut_match_set_name_last  #105 (line in Coconut source)
                init = _coconut_match_set_name_init  #105 (line in Coconut source)
                if last != "..":  #105 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #105 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #105 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #105 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((*init, last), ".." if last != "..")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #105 (line in Coconut source)

                    return _coconut_tail_call_of(tuple)(init)  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut_match_check_0 = False  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                if _coconut_match_args[1] == "":  #106 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                done = _coconut_match_set_name_done  #106 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #106 (line in Coconut source)
                    done, = _coconut_match_iterators_0.finish((0,), done)  #106 (line in Coconut source)

                return done  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                if _coconut_match_args[1] == ".":  #107 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                done = _coconut_match_set_name_done  #107 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #107 (line in Coconut source)
                    done, = _coconut_match_iterators_0.finish((0,), done)  #107 (line in Coconut source)

                return done  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #108 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_3  #108 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_4  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                done = _coconut_match_set_name_done  #108 (line in Coconut source)
                part = _coconut_match_set_name_part  #108 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #108 (line in Coconut source)
                    done, = _coconut_match_iterators_0.finish((0,), done)  #108 (line in Coconut source)

                return (*done, part)  #108 (line in Coconut source)



        if _coconut_match_check_0 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _simplify', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




@_coconut_tco  #111 (line in Coconut source)
def normaliseEx(path: str) -> str:  #111 (line in Coconut source)
    """
    normaliseEx :: FilePath -> FilePath
    -- without empty parts, ., or .. after a directory (which can change what
    --  a path means if the directory is a link)
    """  #116 (line in Coconut source)
    _coconut_where_standard_0 = toStandard(path)  #124 (line in Coconut source)
    _coconut_where_drive_0 = "/" if _on_windows and _coconut_where_standard_0.startswith("//") else ""  #125 (line in Coconut source)
    _coconut_where_rooted_0 = _coconut_where_standard_0.startswith("/")  #126 (line in Coconut source)
    _coconut_where_trailing_0 = _coconut_where_standard_0.endswith("/")  #127 (line in Coconut source)
    _coconut_where_parts_0: T.Tuple[str, ...] = (reduce)(_simplify, _coconut_where_standard_0.split("/"), ())  #128 (line in Coconut source)


    return _coconut_tail_call_of(toNative)(_coconut_where_drive_0 + (  #117 (line in Coconut source)
        ("/" if _coconut_where_rooted_0 else "") + "/".join(_coconut_where_parts_0) + ("/" if _coconut_where_trailing_0 else "") if  #118 (line in Coconut source)
        _coconut_where_parts_0 else "/" if _coconut_where_rooted_0 and  #119 (line in Coconut source)
        _coconut_where_trailing_0 else "/." if  #120 (line in Coconut source)
        _coconut_where_rooted_0 else "./" if  #121 (line in Coconut source)
        _coconut_where_trailing_0 else "."))  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normaliseEx)  #111 (line in Coconut source)


__all__ = [  #131 (line in Coconut source)
    "toNative",  #132 (line in Coconut source)
    "toStandard",  #133 (line in Coconut source)
    "exe",  #134 (line in Coconut source)
    "takeDirectory1",  #135 (line in Coconut source)
    "dropDirectory1",  #136 (line in Coconut source)
    "replaceDirectory1",  #137 (line in Coconut source)
    "makeRelativeEx",  #138 (line in Coconut source)
    "normaliseEx"]  #139 (line in Coconut source)
__all__.extend(_FilePath.__all__)  # NOQA (re-exported; pyright reads this form)  #141 (line in Coconut source)
