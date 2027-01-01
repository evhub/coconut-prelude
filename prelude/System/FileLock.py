#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5500d67d

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/System/FileLock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FileLock (the filelock package): locking files, so that programs can
take turns with what they share. Only programs that lock a file too are kept
out: it can still be read and written.

    unIO(withFileLock("state/open.lock", Exclusive(), _ => migrate))

The file is made if there isn't one, and it's left there. A lock is gone when
the program that has it ends, however that happens.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



import os as _os  #12 (line in Coconut source)
import time as _time  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #17 (line in Coconut source)
from prelude.base.masking import _masked  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.base.windows import lock_file  #19 (line in Coconut source)
from prelude.Control.Exception import bracket  #20 (line in Coconut source)
from prelude.Data.Foldable import mapM_  #21 (line in Coconut source)


class _coconut_union_SharedLock(_coconut.union_base):  #24 (line in Coconut source)
    """
    data SharedLock = Shared | Exclusive
    -- any number can have a Shared lock of a file, but only if nobody has an
    --  Exclusive one
    """  #29 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Shared], _coconut.typing.Type[Exclusive]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SharedLock]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('Shared', 'Exclusive')  #24 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SharedLock = _coconut.class_named(_coconut_py_str('SharedLock'))(_coconut_union_SharedLock)  #24 (line in Coconut source)
class Shared(_coconut_union_SharedLock, _coconut.collections.namedtuple("Shared", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class Exclusive(_coconut_union_SharedLock, _coconut.collections.namedtuple("Exclusive", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    SharedLock: _coconut.typing.TypeAlias = Shared | Exclusive  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_SharedLock.__union_variants__ = (Shared, Exclusive)  #24 (line in Coconut source)
    _coconut_union_SharedLock.__union__ = _coconut_union_SharedLock  #24 (line in Coconut source)
    SharedLock = _coconut_union_SharedLock  #24 (line in Coconut source)

class FileLock():  #34 (line in Coconut source)
    """
    data FileLock
    -- a lock that's held, until unlockFile
    """  #38 (line in Coconut source)
    __slots__ = ("_fd", "path")  #39 (line in Coconut source)

    def __init__(self, fd: int, path: str) -> None:  #41 (line in Coconut source)
        self._fd: _coconut.typing.Optional[int] = fd  #42 (line in Coconut source)
        self.path = path  #43 (line in Coconut source)


    def _release(self) -> Unit:  #45 (line in Coconut source)
        fd = self._fd  #46 (line in Coconut source)
        self._fd = None  # NOQA (it can only be closed once)  #47 (line in Coconut source)
        if fd is not None:  #48 (line in Coconut source)
            _os.close(fd)  #49 (line in Coconut source)
        return ()  #50 (line in Coconut source)


    def __repr__(self) -> str:  #52 (line in Coconut source)
        return f"<FileLock {self.path!r}>"  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #52 (line in Coconut source)

def _try(path: str, lock: SharedLock) -> _coconut.typing.Optional[FileLock]:  #55 (line in Coconut source)
    # (Python's files aren't inherited by other programs, which would keep the lock)
    fd = _os.open(path, _os.O_RDWR | _os.O_CREAT, 0o666)  #57 (line in Coconut source)
    held = FileLock(fd, path)  #58 (line in Coconut source)
    try:  #59 (line in Coconut source)
        if lock_file(fd, (_coconut.isinstance)(lock, Exclusive)):  #60 (line in Coconut source)
            return held  #61 (line in Coconut source)
    except BaseException:  #62 (line in Coconut source)
        held._release()  #63 (line in Coconut source)
        raise  #64 (line in Coconut source)
    held._release()  #65 (line in Coconut source)
    return None  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try)  #55 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _wait(path: str, lock: SharedLock) -> FileLock:  #69 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := _try(path, lock)) is None:  #70 (line in Coconut source)
        return _coconut_tail_call_of(_wait_again)(path, lock)  #70 (line in Coconut source)
    return __coconut_none_coalesce_0__  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #69 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _wait_again(path: str, lock: SharedLock) -> FileLock:  #73 (line in Coconut source)
    _interruptible_point()  #74 (line in Coconut source)
    _time.sleep(0.01)  #75 (line in Coconut source)
    return _coconut_tail_call_of(_wait)(path, lock)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_again)  #73 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def lockFile(path: str, lock: SharedLock) -> IO[FileLock]:  #79 (line in Coconut source)
    """
    lockFile :: FilePath -> SharedLock -> IO FileLock
    -- waits for as long as it's locked by somebody else, which another part
    --  of the same program is too
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: _wait(path, lock)))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lockFile)  #79 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def tryLockFile(path: str, lock: SharedLock) -> IO[Maybe[FileLock]]:  #88 (line in Coconut source)
    """
    tryLockFile :: FilePath -> SharedLock -> IO (Maybe FileLock)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: _maybe(_try(path, lock))))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryLockFile)  #88 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #95 (line in Coconut source)
    if x is None:  #95 (line in Coconut source)
        return nothing  #95 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def unlockFile(lock: FileLock) -> IO[Unit]:  #98 (line in Coconut source)
    """
    unlockFile :: FileLock -> IO ()
    -- does nothing the second time
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lock._release))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlockFile)  #98 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def withFileLock(path: str, lock: SharedLock, func: _coconut.typing.Callable[[FileLock], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #106 (line in Coconut source)
    """
    withFileLock :: FilePath -> SharedLock -> (FileLock -> IO a) -> IO a
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(lockFile(path, lock), unlockFile, func)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFileLock)  #106 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def withTryFileLock(  #113 (line in Coconut source)
    path: str,  #114 (line in Coconut source)
    lock: SharedLock,  #115 (line in Coconut source)
    func: _coconut.typing.Callable[[FileLock], IO[_coconut_typevar_A_2]]  #116 (line in Coconut source)
    ) -> IO[Maybe[_coconut_typevar_A_2]]:  #117 (line in Coconut source)
    """
    withTryFileLock :: FilePath -> SharedLock -> (FileLock -> IO a) -> IO (Maybe a)
    -- does nothing if the file is locked
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #122 (line in Coconut source)
        tryLockFile(path, lock),  #123 (line in Coconut source)
        _coconut_partial(mapM_, unlockFile),  #124 (line in Coconut source)
        lambda found: _with(found, func))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTryFileLock)  #113 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _with(found: Maybe[FileLock], func: _coconut.typing.Callable[[FileLock], IO[T.Any]]) -> IO[Maybe[T.Any]]:  #129 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #131 (line in Coconut source)
            held = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #131 (line in Coconut source)
            return func(held).__fmap__(Just)  #131 (line in Coconut source)
        return IO.__pure__(nothing)  #132 (line in Coconut source)


else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('1 found, func', {"found": 'Maybe[FileLock]', "func": '_coconut.typing.Callable[[FileLock], IO[T.Any]]', "return": 'IO[Maybe[T.Any]]'})  #129 (line in Coconut source)
    def _with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #131 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1  #131 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_held = _coconut_match_temp_2[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #131 (line in Coconut source)
                        _coconut_match_check_0 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                held = _coconut_match_set_name_held  #131 (line in Coconut source)
                func = _coconut_match_set_name_func  #131 (line in Coconut source)

                return _coconut_tail_call_of(func(held).__fmap__)(Just)  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(nothing)  #132 (line in Coconut source)



        if not _coconut_match_check_0:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #129 (line in Coconut source)




__all__ = [  #135 (line in Coconut source)
    "SharedLock",  #136 (line in Coconut source)
    "Shared",  #137 (line in Coconut source)
    "Exclusive",  #138 (line in Coconut source)
    "FileLock",  #139 (line in Coconut source)
    "lockFile",  #140 (line in Coconut source)
    "tryLockFile",  #141 (line in Coconut source)
    "unlockFile",  #142 (line in Coconut source)
    "withFileLock",  #143 (line in Coconut source)
    "withTryFileLock"]  #144 (line in Coconut source)
