#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9dc5d818

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Derived.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Derived: helpers for rules.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import filecmp as _filecmp  #5 (line in Coconut source)
import hashlib as _hashlib  #6 (line in Coconut source)
import os as _os  #7 (line in Coconut source)
import shutil as _shutil  #8 (line in Coconut source)
import tempfile as _tempfile  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.classes import seqM  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import actionBracket  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getShakeOptions  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putVerbose  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getShakeOptionsRules  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import makeDirectories  #23 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import need  #23 (line in Coconut source)


def _read(path: str) -> str:  #26 (line in Coconut source)
    with open(path, encoding="utf-8", newline="") as file:  #27 (line in Coconut source)
        return file.read()  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #26 (line in Coconut source)


def _remove(path: str) -> None:  #31 (line in Coconut source)
    # (writing to a link would write to what it links to)
    if _os.path.lexists(path):  #33 (line in Coconut source)
        _os.remove(path)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #31 (line in Coconut source)


def _write(path: str, text: str) -> (_coconut.typing.Tuple[()]):  #37 (line in Coconut source)
    _remove(path)  #38 (line in Coconut source)
    with open(path, "w", encoding="utf-8", newline="") as file:  #39 (line in Coconut source)
        file.write(text)  #40 (line in Coconut source)
    return ()  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #37 (line in Coconut source)


def _copy(old: str, new: str) -> (_coconut.typing.Tuple[()]):  #44 (line in Coconut source)
    return (lambda _: ())((_remove(new), _shutil.copy(old, new)))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy)  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def copyFile_(old: str, new: str) -> Action[Unit]:  #47 (line in Coconut source)
    """
    copyFile' :: FilePath -> FilePath -> Action ()
    -- needs old, and copies it to new
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(need([old,]), putVerbose(f"Copying from {old} to {new}")), liftAction((seqM)(  #52 (line in Coconut source)
        makeDirectories([new,]), IO(lambda: _copy(old, new)))))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyFile_)  #47 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def copyFileChanged(old: str, new: str) -> Action[Unit]:  #57 (line in Coconut source)
    """
    copyFileChanged :: FilePath -> FilePath -> Action ()
    -- copyFile', which leaves new alone if it's the same already
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of((bind))((seqM)(need([old,]), liftAction(IO(lambda: _os.path.isfile(new) and _filecmp.cmp(old, new, shallow=False)))),  #62 (line in Coconut source)
        (lambda same: pure(()) if same else copyFile_(old, new)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyFileChanged)  #57 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def readFile_(path: str) -> Action[str]:  #67 (line in Coconut source)
    """
    readFile' :: FilePath -> Action String
    -- needs a file, and reads it
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(need([path,]).__bind__)(lambda _: liftAction(IO(lambda: _read(path))))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile_)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def readFileLines(path: str) -> Action[T.List[str]]:  #75 (line in Coconut source)
    """
    readFileLines :: FilePath -> Action [String]
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(readFile_(path).__fmap__)(((lambda _coconut_obj: _coconut_obj.splitlines()) if TYPE_CHECKING else _coconut.operator.methodcaller("splitlines")))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFileLines)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def writeFile_(path: str, text: str) -> Action[Unit]:  #82 (line in Coconut source)
    """
    writeFile' :: MonadIO m => FilePath -> String -> m ()
    -- writes a file, whose directory is made if it isn't there
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(liftAction)((seqM)(makeDirectories([path,]), IO(lambda: _write(path, text))))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile_)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def writeFileLines(path: str, lines_: _coconut.typing.Sequence[str]) -> Action[Unit]:  #90 (line in Coconut source)
    """
    writeFileLines :: MonadIO m => FilePath -> [String] -> m ()
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(writeFile_)(path, "".join((f"{line}\n" for line in lines_)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFileLines)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def writeFileChangedIO(path: str, text: str) -> IO[Unit]:  #97 (line in Coconut source)
    """
    writeFileChanged, in IO
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(makeDirectories([path,]), IO(  #101 (line in Coconut source)
        lambda: () if _os.path.isfile(path) and _read(path) == text else _write(path, text)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFileChangedIO)  #97 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def writeFileChanged(path: str, text: str) -> Action[Unit]:  #106 (line in Coconut source)
    """
    writeFileChanged :: MonadIO m => FilePath -> String -> m ()
    -- writeFile', which leaves the file alone if that's what is in it, so
    --  that what depends on it doesn't have to be built again
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(liftAction)(writeFileChangedIO(path, text))  #112 (line in Coconut source)


# Temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFileChanged)  #106 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _temporary_file(  #118 (line in Coconut source)
    directory: _coconut.typing.Optional[str]  #119 (line in Coconut source)
    ) -> str:  #120 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #118 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_set_name_handle = _coconut_sentinel  #118 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #118 (line in Coconut source)
            handle = _coconut_sentinel  #118 (line in Coconut source)
            path = _coconut_sentinel  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((handle, path))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #118 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((handle, path))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
        _coconut_match_set_name_handle = _coconut_match_temp_0[0]  #118 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_match_temp_0[1]  #118 (line in Coconut source)
        if _coconut_match_kwargs:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((handle, path))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
        handle = _coconut_match_set_name_handle  #118 (line in Coconut source)
        path = _coconut_match_set_name_path  #118 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #118 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((handle, path))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
        return (_os.close(handle), path  #123 (line in Coconut source)
            )[1]  #124 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_0)))(_tempfile.mkstemp(  #120 (line in Coconut source)
        prefix="extra-file-", dir=directory))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_temporary_file)  #118 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _temporary_directory(directory: _coconut.typing.Optional[str]) -> str:  #127 (line in Coconut source)
    return _coconut_tail_call_of(_tempfile.mkdtemp)(  #127 (line in Coconut source)
        prefix="extra-dir-", dir=directory)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_temporary_directory)  #127 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def _with_temporary(  #132 (line in Coconut source)
    make: _coconut.typing.Callable[[], str],  #133 (line in Coconut source)
    remove: _coconut.typing.Callable[[str], None],  #134 (line in Coconut source)
    act: _coconut.typing.Callable[[str], Action[_coconut_typevar_A_0]]  #135 (line in Coconut source)
    ) -> Action[_coconut_typevar_A_0]:  #136 (line in Coconut source)
    return _coconut_tail_call_of(actionBracket)(IO(make), lambda path: IO(lambda: remove(path)), act)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_temporary)  #132 (line in Coconut source)


_remove_directory: _coconut.typing.Callable[[str], None] = _coconut_partial(_shutil.rmtree, ignore_errors=True)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def withTempFile(act: _coconut.typing.Callable[[str], Action[_coconut_typevar_A_1]]) -> Action[_coconut_typevar_A_1]:  #143 (line in Coconut source)
    """
    withTempFile :: (FilePath -> Action a) -> Action a
    -- act, with a file that's removed afterwards
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_with_temporary)(lambda: _temporary_file(None), _remove, act)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempFile)  #143 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def withTempFileWithin(directory: str, act: _coconut.typing.Callable[[str], Action[_coconut_typevar_A_2]]) -> Action[_coconut_typevar_A_2]:  #151 (line in Coconut source)
    """
    withTempFileWithin :: FilePath -> (FilePath -> Action a) -> Action a
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_with_temporary)(lambda: _temporary_file(directory), _remove, act)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempFileWithin)  #151 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def withTempDir(act: _coconut.typing.Callable[[str], Action[_coconut_typevar_A_3]]) -> Action[_coconut_typevar_A_3]:  #158 (line in Coconut source)
    """
    withTempDir :: (FilePath -> Action a) -> Action a
    -- act, with a directory that's removed afterwards
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_with_temporary)(lambda: _temporary_directory(None), _remove_directory, act)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempDir)  #158 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def withTempDirWithin(directory: str, act: _coconut.typing.Callable[[str], Action[_coconut_typevar_A_4]]) -> Action[_coconut_typevar_A_4]:  #166 (line in Coconut source)
    """
    withTempDirWithin :: FilePath -> (FilePath -> Action a) -> Action a
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_with_temporary)(lambda: _temporary_directory(directory), _remove_directory, act)  #170 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempDirWithin)  #166 (line in Coconut source)


def _hash_files(paths: _coconut.typing.Sequence[str]) -> str:  #176 (line in Coconut source)
    hashed = _hashlib.blake2b(digest_size=16)  #177 (line in Coconut source)
    consume(map(lambda path: hashed.update(_hash_file(path)), paths))  #178 (line in Coconut source)
    return f"hash-{hashed.hexdigest()}"  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_files)  #176 (line in Coconut source)


def _hash_file(path: str) -> bytes:  #182 (line in Coconut source)
    with open(path, "rb") as file:  #183 (line in Coconut source)
        return _hashlib.blake2b(file.read(), digest_size=16).digest()  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_file)  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def getHashedShakeVersion(paths: _coconut.typing.Sequence[str]) -> IO[str]:  #187 (line in Coconut source)
    """
    getHashedShakeVersion :: [FilePath] -> IO String
    -- something to use as shakeVersion, so that everything is built again if
    --  the files of the build system itself change
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _hash_files(paths))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHashedShakeVersion)  #187 (line in Coconut source)


def _extra(tp: type, opts: ShakeOptions) -> Maybe[T.Any]:  #196 (line in Coconut source)
    return next((Just(value) for value in opts.shakeExtra if type(value) is tp), nothing)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extra)  #196 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def getShakeExtra(tp: type[_coconut_typevar_A_5]) -> Action[Maybe[_coconut_typevar_A_5]]:  #200 (line in Coconut source)
    """
    getShakeExtra :: Typeable a => Action (Maybe a)
    -- shakeExtra's value of type tp
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_extra, tp), getShakeOptions)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getShakeExtra)  #200 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def getShakeExtraRules(tp: type[_coconut_typevar_A_6]) -> Rules[Maybe[_coconut_typevar_A_6]]:  #208 (line in Coconut source)
    """
    getShakeExtraRules :: Typeable a => Rules (Maybe a)
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_extra, tp), getShakeOptionsRules)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getShakeExtraRules)  #208 (line in Coconut source)


def addShakeExtra(value: T.Any, extra: _coconut.typing.Sequence[T.Any]) -> T.Tuple[T.Any, ...]:  #215 (line in Coconut source)
    """
    addShakeExtra :: Typeable a => a -> HashMap TypeRep Dynamic -> HashMap TypeRep Dynamic
    -- extra, with value instead of any other value of its type
    """  #219 (line in Coconut source)
    return (*(other for other in extra if type(other) is not type(value)), value)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addShakeExtra)  #215 (line in Coconut source)


__all__ = [  #223 (line in Coconut source)
    "copyFile_",  #224 (line in Coconut source)
    "copyFileChanged",  #225 (line in Coconut source)
    "readFile_",  #226 (line in Coconut source)
    "readFileLines",  #227 (line in Coconut source)
    "writeFile_",  #228 (line in Coconut source)
    "writeFileLines",  #229 (line in Coconut source)
    "writeFileChangedIO",  #230 (line in Coconut source)
    "writeFileChanged",  #231 (line in Coconut source)
    "withTempFile",  #232 (line in Coconut source)
    "withTempFileWithin",  #233 (line in Coconut source)
    "withTempDir",  #234 (line in Coconut source)
    "withTempDirWithin",  #235 (line in Coconut source)
    "getHashedShakeVersion",  #236 (line in Coconut source)
    "getShakeExtra",  #237 (line in Coconut source)
    "getShakeExtraRules",  #238 (line in Coconut source)
    "addShakeExtra"]  #239 (line in Coconut source)
