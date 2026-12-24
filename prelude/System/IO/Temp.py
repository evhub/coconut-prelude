#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcb7f118f

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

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
from prelude.System.IO import hClose  # NOQA (openBinaryTempFile is re-exported)  #20 (line in Coconut source)
from prelude.System.IO import openBinaryTempFile  # NOQA (openBinaryTempFile is re-exported)  #20 (line in Coconut source)
from prelude.System.IO import openTempFile  # NOQA (openBinaryTempFile is re-exported)  #20 (line in Coconut source)

openNewBinaryFile = openBinaryTempFile  #22 (line in Coconut source)

#: getCanonicalTemporaryDirectory :: IO FilePath
getCanonicalTemporaryDirectory: IO[str] = (bind)(getTemporaryDirectory, canonicalizePath)  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def createTempDirectory(directory: str, template: str) -> IO[str]:  #28 (line in Coconut source)
    """
    createTempDirectory :: FilePath -> String -> IO FilePath
    -- creates a directory in directory whose name starts with template, for
    --  only its owner to use. Deleting it is up to you
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _tempfile.mkdtemp(prefix=template + "-", dir=directory))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTempDirectory)  #28 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def createTempFileName(directory: str, template: str) -> IO[str]:  #37 (line in Coconut source)
    """
    createTempFileName :: FilePath -> String -> IO FilePath
    -- a name that isn't in use, in a new directory that nobody else can use
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(_os.path.join, {1: template}, 2, ()), createTempDirectory(directory, template))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTempFileName)  #37 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def writeTempFile(directory: str, template: str, contents: str) -> IO[str]:  #45 (line in Coconut source)
    """
    writeTempFile :: FilePath -> String -> String -> IO FilePath
    """  #48 (line in Coconut source)

    def write(path: str, handle: T.Any) -> str:  #50 (line in Coconut source)
        with handle:  #51 (line in Coconut source)
            handle.write(contents)  #52 (line in Coconut source)
        return path  #53 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"str": lambda: str, "T": lambda: T})  #50 (line in Coconut source)


    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(write(path, handle)) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        @_coconut_tco  #55 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #55 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
            _coconut_match_check_0 = False  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #55 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #55 (line in Coconut source)
                path = _coconut_sentinel  #55 (line in Coconut source)
                handle = _coconut_sentinel  #55 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #55 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0[0]  #55 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_0[1]  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                path = _coconut_match_set_name_path  #55 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #55 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #55 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return openTempFile(directory, template) |> fmap$(def ((path, handle)) => write(path, handle))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
            if _coconut_match_check_0 is False:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('return openTempFile(directory, template) |> fmap$(def ((path, handle)) => write(path, handle))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            return _coconut_tail_call_of(write)(path, handle)  #55 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(write(path, handle)) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), openTempFile(directory, template))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTempFile)  #45 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def writeSystemTempFile(template: str, contents: str) -> IO[str]:  #58 (line in Coconut source)
    """
    writeSystemTempFile :: String -> String -> IO FilePath
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getCanonicalTemporaryDirectory, (_coconut_complex_partial(writeTempFile, {1: template, 2: contents}, 3, ())))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeSystemTempFile)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def emptyTempFile(directory: str, template: str) -> IO[str]:  #65 (line in Coconut source)
    """
    emptyTempFile :: FilePath -> String -> IO FilePath
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(writeTempFile)(directory, template, "")  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyTempFile)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def emptySystemTempFile(template: str) -> IO[str]:  #72 (line in Coconut source)
    """
    emptySystemTempFile :: String -> IO FilePath
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(writeSystemTempFile)(template, "")  #76 (line in Coconut source)


# Deleting them afterward:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptySystemTempFile)  #72 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _ignoring_errors(io: IO[Unit]) -> T.Any:  #82 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(try_(io, OSError))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignoring_errors)  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def withTempFile(directory: str, template: str, use: _coconut.typing.Callable[[str, T.Any], T.Any]) -> T.Any:  #85 (line in Coconut source)
    """
    withTempFile :: (MonadIO m, MonadMask m) => FilePath -> String -> (FilePath -> Handle -> m a) -> m a
    -- creates a file (see openTempFile), and closes and deletes it afterward
    """  #89 (line in Coconut source)
    if TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((bind)(liftIO(hClose(handle)), (lambda _: _ignoring_errors(removeFile(path))))) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #92 (line in Coconut source)
    else:  #90 (line in Coconut source)
        @_coconut_tco  #90 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #90 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
            _coconut_match_check_1 = False  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #90 (line in Coconut source)
                path = _coconut_sentinel  #90 (line in Coconut source)
                handle = _coconut_sentinel  #90 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #90 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #90 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_1[0]  #90 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_1[1]  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                path = _coconut_match_set_name_path  #90 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #90 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #90 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((path, handle)) => liftIO(hClose(handle)) `bind` (_ => _ignoring_errors(removeFile(path)))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
            if _coconut_match_check_1 is False:  #90 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((path, handle)) => liftIO(hClose(handle)) `bind` (_ => _ignoring_errors(removeFile(path)))),', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)
            return _coconut_tail_call_of((bind))(liftIO(hClose(handle)), (lambda _: _ignoring_errors(removeFile(path))))  #92 (line in Coconut source)

    if TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(use(path, handle)) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #93 (line in Coconut source)
    else:  #90 (line in Coconut source)
        @_coconut_tco  #90 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #90 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
            _coconut_match_check_2 = False  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #90 (line in Coconut source)
                path = _coconut_sentinel  #90 (line in Coconut source)
                handle = _coconut_sentinel  #90 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #90 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #90 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_2[0]  #90 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_2[1]  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_2 = True  #90 (line in Coconut source)
            if _coconut_match_check_2:  #90 (line in Coconut source)
                path = _coconut_match_set_name_path  #90 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #90 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #90 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((path, handle)) => use(path, handle)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
            if _coconut_match_check_2 is False:  #90 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((path, handle)) => use(path, handle)),', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)
            return _coconut_tail_call_of(use)(path, handle)  #93 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(  #90 (line in Coconut source)
        liftIO(openTempFile(directory, template)),  #91 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((bind)(liftIO(hClose(handle)), (lambda _: _ignoring_errors(removeFile(path))))) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #92 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(use(path, handle)) for [path, handle] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempFile)  #85 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def withTempDirectory(directory: str, template: str, use: _coconut.typing.Callable[[str], T.Any]) -> T.Any:  #97 (line in Coconut source)
    """
    withTempDirectory :: (MonadIO m, MonadMask m) => FilePath -> String -> (FilePath -> m a) -> m a
    -- creates a directory (see createTempDirectory), and deletes it and
    --  everything in it afterward
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(liftIO(createTempDirectory(directory, template)), _coconut_base_compose(removeDirectoryRecursive, (_ignoring_errors, 0, False)), use)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempDirectory)  #97 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def withSystemTempFile(template: str, use: _coconut.typing.Callable[[str, T.Any], T.Any]) -> T.Any:  #106 (line in Coconut source)
    """
    withSystemTempFile :: (MonadIO m, MonadMask m) => String -> (FilePath -> Handle -> m a) -> m a
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getCanonicalTemporaryDirectory), (_coconut_complex_partial(withTempFile, {1: template, 2: use}, 3, ())))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemTempFile)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def withSystemTempDirectory(template: str, use: _coconut.typing.Callable[[str], T.Any]) -> T.Any:  #113 (line in Coconut source)
    """
    withSystemTempDirectory :: (MonadIO m, MonadMask m) => String -> (FilePath -> m a) -> m a
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getCanonicalTemporaryDirectory), (_coconut_complex_partial(withTempDirectory, {1: template, 2: use}, 3, ())))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemTempDirectory)  #113 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "openTempFile",  #121 (line in Coconut source)
    "openBinaryTempFile",  #122 (line in Coconut source)
    "openNewBinaryFile",  #123 (line in Coconut source)
    "getCanonicalTemporaryDirectory",  #124 (line in Coconut source)
    "createTempDirectory",  #125 (line in Coconut source)
    "createTempFileName",  #126 (line in Coconut source)
    "writeTempFile",  #127 (line in Coconut source)
    "writeSystemTempFile",  #128 (line in Coconut source)
    "emptyTempFile",  #129 (line in Coconut source)
    "emptySystemTempFile",  #130 (line in Coconut source)
    "withTempFile",  #131 (line in Coconut source)
    "withTempDirectory",  #132 (line in Coconut source)
    "withSystemTempFile",  #133 (line in Coconut source)
    "withSystemTempDirectory"]  #134 (line in Coconut source)
