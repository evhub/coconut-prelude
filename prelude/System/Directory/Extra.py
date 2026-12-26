#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcb9bfe09

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/System/Directory/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Directory.Extra (the extra package): listing files, along with everything
in System.Directory. The paths listed start with the directory they're in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import os as _os  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.Monad.Extra import concatMapM  #12 (line in Coconut source)
from prelude.Control.Monad.Extra import filterM  #12 (line in Coconut source)
from prelude.Control.Monad.Extra import partitionM  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.Directory")  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.System.Directory import *  # NOQA (re-exported)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #13 (line in Coconut source)
import prelude.System.Directory as _Directory  #14 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def listContents(path: str) -> IO[T.List[str]]:  #18 (line in Coconut source)
    """
    listContents :: FilePath -> IO [FilePath]
    -- the files and directories in a directory
    """  #22 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda names: [(_coconut_op_U3c_U2f_U3e)(path, name) for name in sorted(names)], listDirectory(path))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listContents)  #18 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def listDirectories(path: str) -> IO[T.List[str]]:  #26 (line in Coconut source)
    """
    listDirectories :: FilePath -> IO [FilePath]
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of((bind))(listContents(path), _coconut_partial(filterM, doesDirectoryExist))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirectories)  #26 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def listFiles(path: str) -> IO[T.List[str]]:  #33 (line in Coconut source)
    """
    listFiles :: FilePath -> IO [FilePath]
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of((bind))(listContents(path), _coconut_partial(filterM, doesFileExist))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFiles)  #33 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def listFilesInside(pred: _coconut.typing.Callable[[str], IO[bool]], path: str) -> IO[T.List[str]]:  #40 (line in Coconut source)
    """
    listFilesInside :: (FilePath -> IO Bool) -> FilePath -> IO [FilePath]
    -- the files in a directory and in every directory inside it that satisfies pred
    """  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #45 (line in Coconut source)
    def _coconut_where_recurse_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #45 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_match_set_name_dirs = _coconut_sentinel  #50 (line in Coconut source)
            _coconut_match_set_name_files = _coconut_sentinel  #50 (line in Coconut source)
            dirs = _coconut_sentinel  #50 (line in Coconut source)
            files = _coconut_sentinel  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('def recurse((dirs, files))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('def recurse((dirs, files))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
        _coconut_match_set_name_dirs = _coconut_match_temp_0[0]  #50 (line in Coconut source)
        _coconut_match_set_name_files = _coconut_match_temp_0[1]  #50 (line in Coconut source)
        if _coconut_match_kwargs:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('def recurse((dirs, files))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
        dirs = _coconut_match_set_name_dirs  #50 (line in Coconut source)
        files = _coconut_match_set_name_files  #50 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #50 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def recurse((dirs, files))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #50 (line in Coconut source)
            lambda more: files + more,  #51 (line in Coconut source)
            concatMapM(_coconut_partial(listFilesInside, pred), dirs))  #50 (line in Coconut source)


    if TYPE_CHECKING:  #50 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_recurse_0)  # type: ignore  #50 (line in Coconut source)
        def _coconut_where_recurse_0(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #50 (line in Coconut source)


    return _coconut_tail_call_of((bind))(pred(path),  #45 (line in Coconut source)
        (lambda ok: (bind)((bind)(listContents(path), _coconut_partial(partitionM,  #46 (line in Coconut source)
            doesDirectoryExist)), _coconut_where_recurse_0)  #47 (line in Coconut source)
        if ok else pure([])))  #48 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFilesInside)  #40 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def listFilesRecursive(path: str) -> IO[T.List[str]]:  #55 (line in Coconut source)
    """
    listFilesRecursive :: FilePath -> IO [FilePath]
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(listFilesInside)(const(pure(True)), path)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFilesRecursive)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def createDirectoryPrivate(path: str) -> IO[Unit]:  #62 (line in Coconut source)
    """
    createDirectoryPrivate :: String -> IO ()
    -- a directory that only the current user can use
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _os.mkdir(path, 0o700)) is None else __coconut_none_coalesce_0__))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectoryPrivate)  #62 (line in Coconut source)


__all__ = [  #70 (line in Coconut source)
    "listContents",  #71 (line in Coconut source)
    "listDirectories",  #72 (line in Coconut source)
    "listFiles",  #73 (line in Coconut source)
    "listFilesInside",  #74 (line in Coconut source)
    "listFilesRecursive",  #75 (line in Coconut source)
    "createDirectoryPrivate"]  #76 (line in Coconut source)
__all__.extend(_Directory.__all__)  # NOQA (re-exported; pyright reads this form)  #78 (line in Coconut source)
