#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4c2d385

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/UnliftIO/IO/File.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
UnliftIO.IO.File (the unliftio package): writing files so that nobody sees one
half written, or loses it if the power goes out.

    writeBinaryFileAtomic("settings.json", settings)

An atomic write goes to a temporary file, which replaces the real one when
it's all there: an exception, or a crash, leaves the old file as it was.
A durable one is on the disk by the time that it's done, instead of in the
operating system's memory. (On Windows, directories can't be synced.)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
import os as _os  #14 (line in Coconut source)
import shutil as _shutil  #15 (line in Coconut source)

from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Control.Exception import bracket  #19 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #19 (line in Coconut source)
from prelude.Control.Monad import unless  #20 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #21 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import unlifted  #21 (line in Coconut source)
from prelude.System.FilePath import splitFileName  #22 (line in Coconut source)
from prelude.System.IO import AppendMode  #23 (line in Coconut source)
from prelude.System.IO import Handle  #23 (line in Coconut source)
from prelude.System.IO import IOMode  #23 (line in Coconut source)
from prelude.System.IO import ReadMode  #23 (line in Coconut source)
from prelude.System.IO import WriteMode  #23 (line in Coconut source)
from prelude.System.IO import hClose  #23 (line in Coconut source)
from prelude.System.IO import openBinaryFile  #23 (line in Coconut source)
from prelude.System.IO import openBinaryTempFileWithDefaultPermissions  #23 (line in Coconut source)
from prelude.System.IO import withBinaryFile  #23 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    _Action = _coconut.TypeAliasType("_Action", '_coconut.typing.Callable[[Handle], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _Action = _coconut_type_alias('_Action', '_coconut.typing.Callable[[Handle], IO[T.Any]]', _coconut.globals())  #35 (line in Coconut source)



def _sync_handle(h: Handle) -> (_coconut.typing.Tuple[()]):  #38 (line in Coconut source)
    h.flush()  #39 (line in Coconut source)
    _os.fsync(h.fileno())  #40 (line in Coconut source)
    return ()  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sync_handle)  #38 (line in Coconut source)


def _directory(path: str) -> str:  #44 (line in Coconut source)
    return _os.path.dirname(path) or "."  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory)  #44 (line in Coconut source)


def _sync_directory(path: str) -> (_coconut.typing.Tuple[()]):  #47 (line in Coconut source)
    """Syncs a directory: what files there are in it, and not what's in them."""  #48 (line in Coconut source)
    if _os.name == "posix":  #49 (line in Coconut source)
        fd = _os.open(path, _os.O_RDONLY)  #50 (line in Coconut source)
        try:  #51 (line in Coconut source)
            _os.fsync(fd)  #52 (line in Coconut source)
        finally:  #53 (line in Coconut source)
            _os.close(fd)  #54 (line in Coconut source)
    return ()  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sync_directory)  #47 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _sync(path: str, h: Handle) -> IO[Unit]:  #58 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _sync_handle(h)).__bind__)(lambda _: IO(lambda: _sync_directory(_directory(path))))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sync)  #58 (line in Coconut source)


@lifted  #62 (line in Coconut source)
@_coconut_tco  #63 (line in Coconut source)
@_coconut_lazy_annotated  #63 (line in Coconut source)
def ensureFileDurable(path: str) -> IO[Unit]:  #63 (line in Coconut source)
    """
    ensureFileDurable :: MonadIO m => FilePath -> m ()
    -- makes sure that a file is on the disk
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(withBinaryFile)(path, AppendMode(), lambda h: _sync(path, h))  #68 (line in Coconut source)



@_coconut_tco  #71 (line in Coconut source)
def _durably(path: str, mode: IOMode, action: _Action) -> IO[T.Any]:  #71 (line in Coconut source)
    return _coconut_tail_call_of(withBinaryFile)(path, mode, action if mode == ReadMode() else lambda h: (  #72 (line in Coconut source)
        action(h).__bind__(lambda result: _sync(path, h).__fmap__(lambda _: result))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_durably)  #71 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def withBinaryFileDurable(path: str, mode: IOMode, action: _coconut.typing.Callable[[Handle], T.Any]) -> T.Any:  #77 (line in Coconut source)
    """
    withBinaryFileDurable :: MonadUnliftIO m => FilePath -> IOMode -> (Handle -> m r) -> m r
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(unlifted(_durably, 2))(path, mode, action)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBinaryFileDurable)  #77 (line in Coconut source)


def _fill(path: str, temp: str, mode: IOMode) -> (_coconut.typing.Tuple[()]):  #84 (line in Coconut source)
    """Gives the file that will replace another its permissions, and its contents if they matter."""  #85 (line in Coconut source)
    if _os.path.exists(path):  #86 (line in Coconut source)
        _shutil.copymode(path, temp)  #87 (line in Coconut source)
        if mode != WriteMode():  #88 (line in Coconut source)
            _shutil.copyfile(path, temp)  #89 (line in Coconut source)
    return ()  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #84 (line in Coconut source)


def _remove(temp: str) -> (_coconut.typing.Tuple[()]):  #93 (line in Coconut source)
    if _os.path.exists(temp):  #94 (line in Coconut source)
        _os.remove(temp)  #95 (line in Coconut source)
    return ()  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #93 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _atomically(durable: bool, path: str, mode: IOMode, action: _Action) -> IO[T.Any]:  #99 (line in Coconut source)
    _coconut_where_directory_0, _coconut_where_name_0 = splitFileName(path)  #120 (line in Coconut source)

    @_coconut_tco  #122 (line in Coconut source)
    def _coconut_where_inner_0(h: Handle) -> IO[T.Any]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(action(h).__bind__)(  #123 (line in Coconut source)
            lambda result: IO(lambda: (_sync_handle(h) if durable else (), result)[1]))  #124 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_inner_0, None, lambda: {"Handle": lambda: Handle, "IO": lambda: IO, "T": lambda: T})  #122 (line in Coconut source)


    if TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(hClose(h).__bind__(  #103 (line in Coconut source)
                    lambda _: IO(lambda: _remove(temp)))) for [temp, h] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #104 (line in Coconut source)
    else:  #100 (line in Coconut source)
        @_coconut_tco  #100 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #100 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_temp = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_match_set_name_h = _coconut.unmatched  #100 (line in Coconut source)
                temp = _coconut.unmatched  #100 (line in Coconut source)
                h = _coconut.unmatched  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((temp, h))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((temp, h))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            _coconut_match_set_name_temp = _coconut_match_temp_0[0]  #100 (line in Coconut source)
            _coconut_match_set_name_h = _coconut_match_temp_0[1]  #100 (line in Coconut source)
            if _coconut_match_kwargs:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((temp, h))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            temp = _coconut_match_set_name_temp  #100 (line in Coconut source)
            h = _coconut_match_set_name_h  #100 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #100 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((temp, h))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
            return _coconut_tail_call_of(hClose(h).__bind__)(  #103 (line in Coconut source)
                        lambda _: IO(lambda: _remove(temp)))  #104 (line in Coconut source)

    if TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_lambda_1 = (  #108 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #107 (line in Coconut source)
                hClose(h)  #108 (line in Coconut source)
                .__bind__(lambda _: IO(lambda: _fill(path, temp, mode)))  #109 (line in Coconut source)
                .__bind__(lambda _: bracket(openBinaryFile(temp, mode), hClose, _coconut_where_inner_0))  #110 (line in Coconut source)
                .__bind__(lambda result: (  #111 (line in Coconut source)
                    IO(lambda: _os.replace(temp, path))  #112 (line in Coconut source)
                    .__bind__(  #113 (line in Coconut source)
                        lambda _: unless(not durable, IO(lambda: _sync_directory(_directory(path)))))  #114 (line in Coconut source)
                    .__fmap__(lambda _: result))))) for [temp, h] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #116 (line in Coconut source)
    else:  #100 (line in Coconut source)
        @_coconut_tco  #100 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #100 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_temp = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_match_set_name_h = _coconut.unmatched  #100 (line in Coconut source)
                temp = _coconut.unmatched  #100 (line in Coconut source)
                h = _coconut.unmatched  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((temp, h))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #100 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((temp, h))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            _coconut_match_set_name_temp = _coconut_match_temp_1[0]  #100 (line in Coconut source)
            _coconut_match_set_name_h = _coconut_match_temp_1[1]  #100 (line in Coconut source)
            if _coconut_match_kwargs:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((temp, h))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            temp = _coconut_match_set_name_temp  #100 (line in Coconut source)
            h = _coconut_match_set_name_h  #100 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #100 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((temp, h))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
            return _coconut_tail_call_of(hClose(h)  #108 (line in Coconut source)
                    .__bind__(lambda _: IO(lambda: _fill(path, temp, mode)))  #109 (line in Coconut source)
                    .__bind__(lambda _: bracket(openBinaryFile(temp, mode), hClose, _coconut_where_inner_0))  #110 (line in Coconut source)
                    .__bind__)(lambda result: (  #111 (line in Coconut source)
                        IO(lambda: _os.replace(temp, path))  #112 (line in Coconut source)
                        .__bind__(  #113 (line in Coconut source)
                            lambda _: unless(not durable, IO(lambda: _sync_directory(_directory(path)))))  #114 (line in Coconut source)
                        .__fmap__(lambda _: result)))  #116 (line in Coconut source)

    if mode == ReadMode():  #100 (line in Coconut source)
        return _coconut_tail_call_of(withBinaryFile)(path, mode, action)  #100 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(  #100 (line in Coconut source)
        openBinaryTempFileWithDefaultPermissions(_coconut_where_directory_0 or ".", f".{_coconut_where_name_0}.tmp"), (  #101 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(hClose(h).__bind__(  #103 (line in Coconut source)
                lambda _: IO(lambda: _remove(temp)))) for  #104 (line in Coconut source)
        [temp, h] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (((lambda _coconut_lambda_arg_0: ([((  #107 (line in Coconut source)
            hClose(h)  #108 (line in Coconut source)
            .__bind__(lambda _: IO(lambda: _fill(path, temp, mode)))  #109 (line in Coconut source)
            .__bind__(lambda _: bracket(openBinaryFile(temp, mode), hClose, _coconut_where_inner_0))  #110 (line in Coconut source)
            .__bind__(lambda result: (  #111 (line in Coconut source)
                IO(lambda: _os.replace(temp, path))  #112 (line in Coconut source)
                .__bind__(  #113 (line in Coconut source)
                    lambda _: unless(not durable, IO(lambda: _sync_directory(_directory(path)))))  #114 (line in Coconut source)
                .__fmap__(lambda _: result))))) for  #116 (line in Coconut source)
            [temp, h] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomically)  #99 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def withBinaryFileAtomic(path: str, mode: IOMode, action: _coconut.typing.Callable[[Handle], T.Any]) -> T.Any:  #128 (line in Coconut source)
    """
    withBinaryFileAtomic :: MonadUnliftIO m => FilePath -> IOMode -> (Handle -> m r) -> m r
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(unlifted(_coconut_partial(_atomically, False), 2))(path, mode, action)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBinaryFileAtomic)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def withBinaryFileDurableAtomic(  #135 (line in Coconut source)
    path: str,  #136 (line in Coconut source)
    mode: IOMode,  #137 (line in Coconut source)
    action: _coconut.typing.Callable[[Handle], T.Any]  #138 (line in Coconut source)
    ) -> T.Any:  #139 (line in Coconut source)
    """
    withBinaryFileDurableAtomic :: MonadUnliftIO m => FilePath -> IOMode -> (Handle -> m r) -> m r
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(unlifted(_coconut_partial(_atomically, True), 2))(path, mode, action)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBinaryFileDurableAtomic)  #135 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _writing(with_file: _coconut.typing.Callable[[str, IOMode, _Action], IO[T.Any]]) -> _coconut.typing.Callable[[str, bytes], T.Any]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(lifted)(  #147 (line in Coconut source)
        lambda path, bs: with_file(  #148 (line in Coconut source)
            path, WriteMode(), lambda h: IO(lambda: (h.write(bs), ())[1])))  #149 (line in Coconut source)


#: writeBinaryFile :: MonadIO m => FilePath -> ByteString -> m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_writing)  #146 (line in Coconut source)


writeBinaryFile = _writing(withBinaryFile)  #155 (line in Coconut source)

#: writeBinaryFileAtomic :: MonadIO m => FilePath -> ByteString -> m ()
writeBinaryFileAtomic = _writing(_coconut_partial(_atomically, False))  #158 (line in Coconut source)

#: writeBinaryFileDurable :: MonadIO m => FilePath -> ByteString -> m ()
writeBinaryFileDurable = _writing(_durably)  #161 (line in Coconut source)

#: writeBinaryFileDurableAtomic :: MonadIO m => FilePath -> ByteString -> m ()
writeBinaryFileDurableAtomic = _writing(_coconut_partial(_atomically, True))  #164 (line in Coconut source)


__all__ = [  #167 (line in Coconut source)
    "ensureFileDurable",  #168 (line in Coconut source)
    "withBinaryFileDurable",  #169 (line in Coconut source)
    "withBinaryFileAtomic",  #170 (line in Coconut source)
    "withBinaryFileDurableAtomic",  #171 (line in Coconut source)
    "writeBinaryFile",  #172 (line in Coconut source)
    "writeBinaryFileAtomic",  #173 (line in Coconut source)
    "writeBinaryFileDurable",  #174 (line in Coconut source)
    "writeBinaryFileDurableAtomic"]  #175 (line in Coconut source)
