#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2184b93a

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/base/io.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The IO monad and basic input and output.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import sys as _sys  #6 (line in Coconut source)
import builtins as _builtins  #7 (line in Coconut source)

from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #15 (line in Coconut source)
from prelude.base.trampoline import drive  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.read import read  #17 (line in Coconut source)
from prelude.base.ioerror import _UserIOError  #18 (line in Coconut source)


class IO(_coconut.collections.namedtuple("IO", ('io_func',))):  #21 (line in Coconut source)
    """
    newtype IO a
    -- IO(func) is the IO action that, when run, calls func() and returns its
    --  result; nothing happens until an IO action is run with unIO (or
    --  returned from a function decorated with @runIO); IO is a Monad,
    --  MonadFail, Semigroup, and Monoid, and runs in constant stack space
    """  #28 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('io_func',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io_func,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    @staticmethod  #29 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def __pure__(x: T.Any) -> IO:  #30 (line in Coconut source)
        return _coconut_tail_call(IO, const(x))  #30 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def __fail__(msg: str) -> IO:  #33 (line in Coconut source)
        return _coconut_tail_call(ioError, userError(msg))  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> IO:  #35 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda x: IO(lambda: func(x)))  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __bind__(self, func: T.Any) -> IO:  #38 (line in Coconut source)
        return _coconut_tail_call(IO, Bind(self, func))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __mempty__() -> IO:  #42 (line in Coconut source)
        return _coconut_tail_call(IO, lambda: mempty)  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __mappend__(self, other: IO) -> IO:  #44 (line in Coconut source)
        return _coconut_tail_call(liftA2, mappend, self, other)  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __liftIO__(io: T.Any) -> IO:  #48 (line in Coconut source)
        return _coconut_tail_call(asIO, io)  #48 (line in Coconut source)


    def __repr__(self) -> str:  #50 (line in Coconut source)
        return "<IO>"  #50 (line in Coconut source)



_nullIO: IO = IO(lambda: None)  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def asIO(io: T.Any) -> IO:  #56 (line in Coconut source)
    """
    asIO :: IO a -> IO a
    -- asIO(x) is x `asTypeOf` IO(...), which resolves placeholders like
    --  pure(x) to IO
    """  #61 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), io, _nullIO)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asIO)  #56 (line in Coconut source)


def _run_primitive(func: T.Any, state: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #65 (line in Coconut source)
    return (func(), state)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_primitive)  #65 (line in Coconut source)


def unIO(io: IO) -> T.Any:  #69 (line in Coconut source)
    """
    unIO :: IO a -> a
    -- unIO is an impure function which performs the I/O contained in the
    --  given IO action and returns its result; it is the analogue of
    --  Haskell's runtime running main (see also runIO)
    """  #75 (line in Coconut source)
    return drive(asIO(io), _run_primitive, None, asIO)[0]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unIO)  #69 (line in Coconut source)


unsafePerformIO = unIO  #79 (line in Coconut source)


def runIO(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #82 (line in Coconut source)
    """
    runIO is a decorator that makes a function that returns an IO action
    into one that runs it; e.g.
        @runIO
        @do
        def main():
            name = yield getLine
            yield putStrLn("Hello, " + name)
    defines main() to run the IO action.
    """  #92 (line in Coconut source)
    return lambda *args, **kwargs: unIO(func(*args, **kwargs))  #93 (line in Coconut source)


# Output functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #82 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def putStr(s: str) -> IO:  #99 (line in Coconut source)
    """
    putStr :: String -> IO ()
    """  #102 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (() if (__coconut_none_coalesce_0__ := _builtins.print(s, end="")) is None else __coconut_none_coalesce_0__))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStr)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def putChar(c: str) -> IO:  #106 (line in Coconut source)
    """
    putChar :: Char -> IO ()
    """  #109 (line in Coconut source)
    return _coconut_tail_call(putStr, c)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putChar)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def putStrLn(s: str) -> IO:  #113 (line in Coconut source)
    """
    putStrLn :: String -> IO ()
    """  #116 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (() if (__coconut_none_coalesce_1__ := _builtins.print(s)) is None else __coconut_none_coalesce_1__))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStrLn)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def print(x: T.Any) -> IO:  #120 (line in Coconut source)
    """
    print :: Show a => a -> IO ()
    -- print(x) is an IO action that prints show(x) (see repr for Python syntax)
    """  #124 (line in Coconut source)
    return _coconut_tail_call(putStrLn, show(x))  #125 (line in Coconut source)


# Input functions:

#: getChar :: IO Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(print)  #120 (line in Coconut source)


getChar: IO = IO(lambda: _sys.stdin.read(1))  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)

#: getLine :: IO String
getLine: IO = IO(lambda: _builtins.input())  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

#: getContents :: IO String
getContents: IO = IO(lambda: _sys.stdin.read())  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def interact(func: _coconut.typing.Callable[[str], str]) -> IO:  #140 (line in Coconut source)
    """
    interact :: (String -> String) -> IO ()
    """  #143 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (unIO)(putStr(func(_sys.stdin.read()))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interact)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def readIO(s: str) -> IO:  #147 (line in Coconut source)
    """
    readIO :: Read a => String -> IO a
    """  #150 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: read(s))  #151 (line in Coconut source)


#: readLn :: Read a => IO a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readIO)  #147 (line in Coconut source)


readLn: IO = getLine.__bind__(readIO)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


# Files:

FilePath = str  #160 (line in Coconut source)


def _read_file(path: str) -> str:  #163 (line in Coconut source)
    with open(path) as f:  #164 (line in Coconut source)
        return f.read()  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #163 (line in Coconut source)


def _write_file(path: str, text: str, mode: str) -> T.Tuple[()]:  #168 (line in Coconut source)
    with open(path, mode) as f:  #169 (line in Coconut source)
        f.write(text)  #170 (line in Coconut source)
    return ()  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #168 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def readFile(path: FilePath) -> IO:  #174 (line in Coconut source)
    """
    readFile :: FilePath -> IO String
    """  #177 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _read_file(path))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def writeFile(path: FilePath, text: str) -> IO:  #181 (line in Coconut source)
    """
    writeFile :: FilePath -> String -> IO ()
    """  #184 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _write_file(path, text, "w"))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def appendFile(path: FilePath, text: str) -> IO:  #188 (line in Coconut source)
    """
    appendFile :: FilePath -> String -> IO ()
    """  #191 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _write_file(path, text, "a"))  #192 (line in Coconut source)


# Exceptions:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFile)  #188 (line in Coconut source)


IOError = OSError  #197 (line in Coconut source)


def _raise(err: BaseException) -> T.NoReturn:  #200 (line in Coconut source)
    raise err  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #200 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def ioError(err: BaseException) -> IO:  #204 (line in Coconut source)
    """
    ioError :: IOError -> IO a
    """  #207 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _raise(err))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioError)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def userError(msg: str) -> OSError:  #211 (line in Coconut source)
    """
    userError :: String -> IOError
    -- an OSError (shown as in GHC, "user error (msg)")
    """  #215 (line in Coconut source)
    return _coconut_tail_call(_UserIOError, msg)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(userError)  #211 (line in Coconut source)


__all__ = ["IO", "asIO", "unIO", "unsafePerformIO", "runIO", "putStr", "putChar", "putStrLn", "print", "getChar", "getLine", "getContents", "interact", "readIO", "readLn", "FilePath", "readFile", "writeFile", "appendFile", "IOError", "ioError", "userError"]  #219 (line in Coconut source)
