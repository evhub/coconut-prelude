#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x51b5eeca

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/System/IO/Temp.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Temp (the temporary package): temporary files and directories that
are deleted when you're done with them.

    withSystemTempDirectory("report", path => writeFile(path + "/draft.txt", "...") `seqM` render(path))

The functions named with... work in any MonadMask with IO, such as a StateT.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import os as _os  #10 (line in Coconut source)
import tempfile as _tempfile  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import liftIO  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.Control.Exception import try_  #17 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #18 (line in Coconut source)
from prelude.System.Directory import canonicalizePath  #19 (line in Coconut source)
from prelude.System.Directory import getTemporaryDirectory  #19 (line in Coconut source)
from prelude.System.Directory import removeDirectoryRecursive  #19 (line in Coconut source)
from prelude.System.Directory import removeFile  #19 (line in Coconut source)
from prelude.System.IO import hClose  # NOQA (openBinaryTempFile is re-exported)  #25 (line in Coconut source)
from prelude.System.IO import openBinaryTempFile  # NOQA (openBinaryTempFile is re-exported)  #25 (line in Coconut source)
from prelude.System.IO import openTempFile  # NOQA (openBinaryTempFile is re-exported)  #25 (line in Coconut source)

openNewBinaryFile = openBinaryTempFile  #27 (line in Coconut source)

#: getCanonicalTemporaryDirectory :: IO FilePath
getCanonicalTemporaryDirectory: IO[str] = (bind)(getTemporaryDirectory, canonicalizePath)  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def createTempDirectory(directory: str, template: str) -> IO[str]:  #33 (line in Coconut source)
    """
    createTempDirectory :: FilePath -> String -> IO FilePath
    -- creates a directory in directory whose name starts with template, for
    --  only its owner to use. Deleting it is up to you
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _tempfile.mkdtemp(prefix=template + "-", dir=directory))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTempDirectory)  #33 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def createTempFileName(directory: str, template: str) -> IO[str]:  #42 (line in Coconut source)
    """
    createTempFileName :: FilePath -> String -> IO FilePath
    -- a name that isn't in use, in a new directory that nobody else can use
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(_os.path.join, {1: template}, 2, ()), createTempDirectory(directory, template))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTempFileName)  #42 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def writeTempFile(directory: str, template: str, contents: str) -> IO[str]:  #50 (line in Coconut source)
    """
    writeTempFile :: FilePath -> String -> String -> IO FilePath
    """  #53 (line in Coconut source)

    def write(path: str, handle: T.Any) -> str:  #55 (line in Coconut source)
        with handle:  #56 (line in Coconut source)
            handle.write(contents)  #57 (line in Coconut source)
        return path  #58 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"str": lambda: str, "T": lambda: T})  #55 (line in Coconut source)


    if TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(write(path, handle)) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #61 (line in Coconut source)
    else:  #60 (line in Coconut source)
        @_coconut_tco  #60 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #60 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #60 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut.unmatched  #60 (line in Coconut source)
                path = _coconut.unmatched  #61 (line in Coconut source)
                handle = _coconut.unmatched  #61 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[0]  #60 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_match_temp_0[1]  #60 (line in Coconut source)
            if _coconut_match_kwargs:  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            path = _coconut_match_set_name_path  #60 (line in Coconut source)
            handle = _coconut_match_set_name_handle  #60 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #60 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((path, handle))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
            return _coconut_tail_call_of(write)(path, handle)  #61 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #60 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(write(path, handle)) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #61 (line in Coconut source)
        openTempFile(directory, template))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTempFile)  #50 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def writeSystemTempFile(template: str, contents: str) -> IO[str]:  #65 (line in Coconut source)
    """
    writeSystemTempFile :: String -> String -> IO FilePath
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getCanonicalTemporaryDirectory, (_coconut_complex_partial(writeTempFile, {1: template, 2: contents}, 3, ())))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeSystemTempFile)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def emptyTempFile(directory: str, template: str) -> IO[str]:  #72 (line in Coconut source)
    """
    emptyTempFile :: FilePath -> String -> IO FilePath
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(writeTempFile)(directory, template, "")  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyTempFile)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def emptySystemTempFile(template: str) -> IO[str]:  #79 (line in Coconut source)
    """
    emptySystemTempFile :: String -> IO FilePath
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(writeSystemTempFile)(template, "")  #83 (line in Coconut source)


# Deleting them afterward:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptySystemTempFile)  #79 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _ignoring_errors(io: IO[Unit]) -> T.Any:  #89 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(try_(io, OSError))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignoring_errors)  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def withTempFile(directory: str, template: str, use: _coconut.typing.Callable[[str, T.Any], T.Any]) -> T.Any:  #92 (line in Coconut source)
    """
    withTempFile :: (MonadIO m, MonadMask m) => FilePath -> String -> (FilePath -> Handle -> m a) -> m a
    -- creates a file (see openTempFile), and closes and deletes it afterward
    """  #96 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((bind)(liftIO(hClose(handle)),  #100 (line in Coconut source)
                    (lambda _: _ignoring_errors(removeFile(path))))) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #101 (line in Coconut source)
    else:  #97 (line in Coconut source)
        @_coconut_tco  #97 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #97 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut.unmatched  #97 (line in Coconut source)
                path = _coconut.unmatched  #97 (line in Coconut source)
                handle = _coconut.unmatched  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #97 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_1[0]  #97 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_match_temp_1[1]  #97 (line in Coconut source)
            if _coconut_match_kwargs:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            path = _coconut_match_set_name_path  #97 (line in Coconut source)
            handle = _coconut_match_set_name_handle  #97 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #97 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((path, handle))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
            return _coconut_tail_call_of((bind))(liftIO(hClose(handle)),  #100 (line in Coconut source)
                        (lambda _: _ignoring_errors(removeFile(path))))  #101 (line in Coconut source)

    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(use(path, handle)) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #104 (line in Coconut source)
    else:  #97 (line in Coconut source)
        @_coconut_tco  #97 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #97 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut.unmatched  #97 (line in Coconut source)
                path = _coconut.unmatched  #97 (line in Coconut source)
                handle = _coconut.unmatched  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #97 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_2[0]  #97 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_match_temp_2[1]  #97 (line in Coconut source)
            if _coconut_match_kwargs:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, handle))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            path = _coconut_match_set_name_path  #97 (line in Coconut source)
            handle = _coconut_match_set_name_handle  #97 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #97 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((path, handle))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
            return _coconut_tail_call_of(use)(path, handle)  #104 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(  #97 (line in Coconut source)
        liftIO(openTempFile(directory, template)), (  #98 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((bind)(liftIO(hClose(handle)),  #100 (line in Coconut source)
                (lambda _: _ignoring_errors(removeFile(path))))) for  #101 (line in Coconut source)
        [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), (((lambda _coconut_lambda_arg_0: ([(use(path, handle)) for  #104 (line in Coconut source)
            [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempFile)  #92 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def withTempDirectory(directory: str, template: str, use: _coconut.typing.Callable[[str], T.Any]) -> T.Any:  #108 (line in Coconut source)
    """
    withTempDirectory :: (MonadIO m, MonadMask m) => FilePath -> String -> (FilePath -> m a) -> m a
    -- creates a directory (see createTempDirectory), and deletes it and
    --  everything in it afterward
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #114 (line in Coconut source)
        liftIO(createTempDirectory(directory, template)),  #115 (line in Coconut source)
        _coconut_base_compose(removeDirectoryRecursive, (_ignoring_errors, 0, False)),  #116 (line in Coconut source)
        use)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempDirectory)  #108 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def withSystemTempFile(template: str, use: _coconut.typing.Callable[[str, T.Any], T.Any]) -> T.Any:  #121 (line in Coconut source)
    """
    withSystemTempFile :: (MonadIO m, MonadMask m) => String -> (FilePath -> Handle -> m a) -> m a
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getCanonicalTemporaryDirectory), (_coconut_complex_partial(withTempFile, {1: template, 2: use}, 3, ())))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemTempFile)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def withSystemTempDirectory(template: str, use: _coconut.typing.Callable[[str], T.Any]) -> T.Any:  #128 (line in Coconut source)
    """
    withSystemTempDirectory :: (MonadIO m, MonadMask m) => String -> (FilePath -> m a) -> m a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getCanonicalTemporaryDirectory), (_coconut_complex_partial(withTempDirectory, {1: template, 2: use}, 3, ())))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemTempDirectory)  #128 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "openTempFile",  #136 (line in Coconut source)
    "openBinaryTempFile",  #137 (line in Coconut source)
    "openNewBinaryFile",  #138 (line in Coconut source)
    "getCanonicalTemporaryDirectory",  #139 (line in Coconut source)
    "createTempDirectory",  #140 (line in Coconut source)
    "createTempFileName",  #141 (line in Coconut source)
    "writeTempFile",  #142 (line in Coconut source)
    "writeSystemTempFile",  #143 (line in Coconut source)
    "emptyTempFile",  #144 (line in Coconut source)
    "emptySystemTempFile",  #145 (line in Coconut source)
    "withTempFile",  #146 (line in Coconut source)
    "withTempDirectory",  #147 (line in Coconut source)
    "withSystemTempFile",  #148 (line in Coconut source)
    "withSystemTempDirectory"]  #149 (line in Coconut source)
