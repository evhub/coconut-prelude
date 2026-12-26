#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb44dd0e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/base/io.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The IO monad and basic input and output.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import sys as _sys  #6 (line in Coconut source)
import builtins as _builtins  #7 (line in Coconut source)
import weakref as _weakref  #8 (line in Coconut source)

from prelude.base.classes import Monadic  #10 (line in Coconut source)
from prelude.base.classes import asActionOf  #10 (line in Coconut source)
from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.classes import mempty  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.trampoline import Bind  #17 (line in Coconut source)
from prelude.base.trampoline import drive  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.read import read  #19 (line in Coconut source)
from prelude.base.ioerror import _UserIOError  #20 (line in Coconut source)
from prelude.base.ioerror import _eof_error  #20 (line in Coconut source)
from prelude.base.ioerror import _closed_error  #20 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import _Knot  #21 (line in Coconut source)
from prelude.base.types import FixIOException  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_IO(_coconut.typing.Tuple['_coconut.typing.Union[(_coconut.typing.Callable[[], _coconut_typevar_A_0]), Bind]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('io_func',)  #24 (line in Coconut source)
        def __new__(cls, io_func: '_coconut.typing.Union[(_coconut.typing.Callable[[], _coconut_typevar_A_0]), Bind]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def io_func(self) -> '_coconut.typing.Union[(_coconut.typing.Callable[[], _coconut_typevar_A_0]), Bind]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_IO(_coconut.NamedTuple("IO", [("io_func", '_coconut.typing.Union[(_coconut.typing.Callable[[], _coconut_typevar_A_0]), Bind]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class IO(_coconut_data_fields_IO[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    newtype IO a
    -- IO(func) is the IO action that, when run, calls func() and returns its
    --  result; nothing happens until an IO action is run with unIO (or
    --  returned from a function decorated with @runIO); IO is a Monad,
    --  MonadFail, Semigroup, and Monoid, and runs in constant stack space
    """  #31 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('io_func',)  #24 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        io_func: _coconut.typing.Union[(_coconut.typing.Callable[[], _coconut_typevar_A_0]), Bind]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io_func,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    @staticmethod  #32 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> IO[_coconut_typevar_B_0]:  #33 (line in Coconut source)
        return IO(const(x))  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def __fail__(msg: str) -> IO[T.Any]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(ioError)(userError(msg))  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> IO[_coconut_typevar_B_1]:  #38 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: IO(lambda: func(x)))  #39 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[_coconut_typevar_B_2]]) -> IO[_coconut_typevar_B_2]:  #41 (line in Coconut source)
        return IO(Bind(self, func))  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __mempty__() -> IO[T.Any]:  #45 (line in Coconut source)
        return IO(lambda: mempty)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __mappend__(self, other: IO[_coconut_typevar_B_3]) -> IO[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def __liftIO__(io: T.Any) -> IO[T.Any]:  #51 (line in Coconut source)
        return _coconut_tail_call_of(asIO)(io)  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def __mfix__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> IO:  #54 (line in Coconut source)
        return _coconut_tail_call_of(fixIO)(func)  #54 (line in Coconut source)


    def __repr__(self) -> str:  #56 (line in Coconut source)
        return "<IO>"  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('io_func',))  #56 (line in Coconut source)

_nullIO: IO[T.Any] = IO(lambda: None)  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def asIO(io: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #62 (line in Coconut source)
    """
    asIO :: IO a -> IO a
    -- asIO(x) is x `asTypeOf` IO(...), which resolves placeholders like
    --  pure(x) to IO
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(io, _nullIO)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asIO)  #62 (line in Coconut source)


def _run_primitive(func: T.Any, state: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #71 (line in Coconut source)
    return (func(), state)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_primitive)  #71 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)

def unIO(io: IO[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #75 (line in Coconut source)
    """
    unIO :: IO a -> a
    -- unIO is an impure function which performs the I/O contained in the
    --  given IO action and returns its result; it is the analogue of
    --  Haskell's runtime running main (see also runIO)
    """  #81 (line in Coconut source)
    return drive(asIO(io), _run_primitive, None, asIO)[0]  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unIO)  #75 (line in Coconut source)


unsafePerformIO = unIO  #85 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def fixIO(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], _coconut_typevar_A_3]], IO[_coconut_typevar_A_3]]) -> IO[_coconut_typevar_A_3]:  #88 (line in Coconut source)
    """
    fixIO :: (a -> IO a) -> IO a
    -- func receives a thunk for the action's own result, which raises
    --  FixIOException if it's forced before the action finishes; e.g.
    --  fixIO(xs => pure(Node(1, xs))) builds a cyclic structure
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _Knot(FixIOException)).__bind__)(lambda knot: asIO(func(knot)).__fmap__(knot.tie))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixIO)  #88 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_P_0 = _coconut.typing.ParamSpec("_coconut_typevar_P_0")  #98 (line in Coconut source)

def runIO(func: _coconut.typing.Callable[_coconut_typevar_P_0, IO[_coconut_typevar_A_4]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, _coconut_typevar_A_4]:  #98 (line in Coconut source)
    """
    runIO is a decorator that makes a function that returns an IO action
    into one that runs it; e.g.
        @runIO
        @do
        def main():
            name = yield getLine
            yield putStrLn("Hello, " + name)
    defines main() to run the IO action.
    """  #108 (line in Coconut source)
    return lambda *args, **kwargs: unIO(func(*args, **kwargs))  #109 (line in Coconut source)


# Output functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #98 (line in Coconut source)


class _StdHandle():  #115 (line in Coconut source)
    """A handle that always refers to the current sys.<name>."""  #116 (line in Coconut source)
    __slots__ = ("_name",)  #117 (line in Coconut source)

    def __init__(self, name: str) -> None:  #119 (line in Coconut source)
        self._name = name  # NOQA (initialization)  #120 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __getattr__(self, attr: str) -> T.Any:  #122 (line in Coconut source)
        return _coconut_tail_call_of(getattr)(getattr(_sys, self._name), attr)  #122 (line in Coconut source)


    def __repr__(self) -> str:  #124 (line in Coconut source)
        return "<" + self._name + ">"  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #124 (line in Coconut source)

stdin: T.Any = _StdHandle("stdin")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
stdout: T.Any = _StdHandle("stdout")  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
stderr: T.Any = _StdHandle("stderr")  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)

#: The text handles that have been read from here, with the character that
#:  was read ahead of each, or "" (a pipe can't be rewound after looking for
#:  its end, and what it has already decoded isn't in its buffer any more).
_ahead: T.Any = _weakref.WeakKeyDictionary()  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def _file(handle: T.Any, location: str) -> T.Any:  #137 (line in Coconut source)
        """The file object a handle refers to, which has to be open for location to use it."""  #137 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_StdHandle, _coconut.typing.cast(_StdHandle, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #140 (line in Coconut source)
        if _coconut.is_instance(handle, _coconut_case_instance_0):  #140 (line in Coconut source)
            _coconut_case_handle_0 = handle  #140 (line in Coconut source)
            return _file(  #140 (line in Coconut source)
                getattr(_sys, _coconut_case_handle_0._name), location)  #141 (line in Coconut source)
        _coconut_case_handle_1 = handle  #143 (line in Coconut source)
        if getattr(_coconut_case_handle_1, "closed", False):  #143 (line in Coconut source)
            raise _closed_error(location, _coconut_case_handle_1)  #144 (line in Coconut source)
        _coconut_case_handle_2 = _coconut_sentinel  #145 (line in Coconut source)
        return _coconut_case_handle_2  #145 (line in Coconut source)


else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('0 handle, location', {"handle": 'T.Any', "location": 'str', "return": 'T.Any'})  #137 (line in Coconut source)
    def _file(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """The file object a handle refers to, which has to be open for location to use it."""  #137 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #137 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #137 (line in Coconut source)
        while True:  #137 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
            if not _coconut_match_check_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #140 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #140 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, _StdHandle):  #140 (line in Coconut source)
                        _coconut_match_set_name_handle = _coconut_match_temp_0  #140 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_match_temp_1  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)
                    handle = _coconut_match_set_name_handle  #140 (line in Coconut source)
                    location = _coconut_match_set_name_location  #140 (line in Coconut source)

                    try:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = _file is _coconut_recursive_func_0  #140 (line in Coconut source)
                    except _coconut.NameError:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = False  #140 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #140 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #140 (line in Coconut source)
                            getattr(_sys, handle._name), location)  #141 (line in Coconut source)
                        continue  #140 (line in Coconut source)
                    else:  #140 (line in Coconut source)
                        return _coconut_tail_call_of(_file)(  #140 (line in Coconut source)
                            getattr(_sys, handle._name), location)  #141 (line in Coconut source)


            if not _coconut_match_check_0:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #143 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #143 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_2  #143 (line in Coconut source)
                    _coconut_match_set_name_location = _coconut_match_temp_3  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    handle = _coconut_match_set_name_handle  #143 (line in Coconut source)
                    location = _coconut_match_set_name_location  #143 (line in Coconut source)
                    if getattr(handle, "closed", False):  #143 (line in Coconut source)

                        raise _closed_error(location, handle)  #144 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        _coconut_match_check_0 = False  #143 (line in Coconut source)

            if not _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handle" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_args[0]  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    handle = _coconut_match_set_name_handle  #145 (line in Coconut source)

                    return handle  #145 (line in Coconut source)



            if _coconut_match_check_0 is False:  #137 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _file', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)
            return None  #137 (line in Coconut source)

    _coconut_recursive_func_0 = _file  #137 (line in Coconut source)



def _take_ahead(file: T.Any) -> str:  #148 (line in Coconut source)
    """Removes and returns the character read ahead of file, if any, before it's read from."""  #149 (line in Coconut source)
    if not (hasattr)(file, "buffer"):  #150 (line in Coconut source)
        return ""  #151 (line in Coconut source)
    c = _ahead.get(file, "")  #152 (line in Coconut source)
    _ahead[file] = ""  # NOQA (the lookahead of a file is part of its position)  #153 (line in Coconut source)
    return c  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_ahead)  #148 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _read_all(handle: T.Any, location: str) -> T.Any:  #157 (line in Coconut source)
    _coconut_where_file_0 = _file(handle, location)  #159 (line in Coconut source)
    _coconut_where_ahead_0 = _take_ahead(_coconut_where_file_0)  #160 (line in Coconut source)


    if _coconut_where_ahead_0:  #158 (line in Coconut source)
        return _coconut_where_ahead_0 + _coconut_where_file_0.read()  #158 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_file_0.read)()  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #157 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _read_char(handle: T.Any, location: str) -> T.Any:  #163 (line in Coconut source)
    file = _file(handle, location)  #164 (line in Coconut source)
    c = _take_ahead(file) or file.read(1)  #165 (line in Coconut source)
    if c:  #166 (line in Coconut source)
        return c  #166 (line in Coconut source)
    return _coconut_tail_call_of(_throw_eof)(location, handle)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_char)  #163 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def _read_line(handle: T.Any, location: str) -> T.Any:  #169 (line in Coconut source)
        """The next line of handle, without its newline."""  #169 (line in Coconut source)

        _coconut_case_handle_3 = handle  #173 (line in Coconut source)
        if _coconut_case_handle_3 is stdin and not _ahead.get(_sys.stdin):  #173 (line in Coconut source)
            _take_ahead(_sys.stdin)  #174 (line in Coconut source)
            result = safe_call(_builtins.input)  #175 (line in Coconut source)
            return (  #176 (line in Coconut source)
                _throw_eof(location, _coconut_case_handle_3) if  #177 (line in Coconut source)
                (isinstance)(result.error, EOFError)  #178 (line in Coconut source)
                else result.unwrap())  #179 (line in Coconut source)
        file = _file(handle, location)  #182 (line in Coconut source)
        ahead = _take_ahead(file)  #183 (line in Coconut source)
        line = (  #184 (line in Coconut source)
            ahead  #185 (line in Coconut source)
            if ahead == "\n"  #186 (line in Coconut source)
            else ahead + file.readline()  #187 (line in Coconut source)
            if ahead  #188 (line in Coconut source)
            else file.readline())  #189 (line in Coconut source)
        return (_throw_eof(location, handle) if not line else line.removesuffix("\n" if (isinstance)(line, str) else b"\n"))  # type: ignore  #191 (line in Coconut source)


else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('0 handle, location', {"handle": 'T.Any', "location": 'str', "return": 'T.Any'})  #169 (line in Coconut source)
    def _read_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """The next line of handle, without its newline."""  #169 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
        # (input has line editing, on a terminal)
        if not _coconut_match_check_1:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #173 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #173 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_4  #173 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_5  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #173 (line in Coconut source)
                location = _coconut_match_set_name_location  #173 (line in Coconut source)
                if handle is stdin and not _ahead.get(_sys.stdin):  #173 (line in Coconut source)

                    _take_ahead(_sys.stdin)  #174 (line in Coconut source)
                    result = safe_call(_builtins.input)  #175 (line in Coconut source)
                    if (isinstance)(result.error, EOFError):  #178 (line in Coconut source)
                        return _coconut_tail_call_of(_throw_eof)(location, handle)  #177 (line in Coconut source)
                    return _coconut_tail_call_of(result.unwrap)()  #179 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut_match_check_1 = False  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("location" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handle")  #181 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("location")  #181 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_temp_6  #181 (line in Coconut source)
                _coconut_match_set_name_location = _coconut_match_temp_7  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #181 (line in Coconut source)
                location = _coconut_match_set_name_location  #181 (line in Coconut source)

                file = _file(handle, location)  #182 (line in Coconut source)
                ahead = _take_ahead(file)  #183 (line in Coconut source)
                line = (  #184 (line in Coconut source)
                    ahead  #185 (line in Coconut source)
                    if ahead == "\n"  #186 (line in Coconut source)
                    else ahead + file.readline()  #187 (line in Coconut source)
                    if ahead  #188 (line in Coconut source)
                    else file.readline())  #189 (line in Coconut source)
                if not line:  # type: ignore  #191 (line in Coconut source)
                    return _coconut_tail_call_of(_throw_eof)(location, handle)  # type: ignore  #191 (line in Coconut source)
                return _coconut_tail_call_of(line.removesuffix)("\n" if (isinstance)(line, str) else b"\n")  # type: ignore  #191 (line in Coconut source)



        if _coconut_match_check_1 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_line', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




def _throw_eof(location: str, handle: T.Any) -> T.NoReturn:  #197 (line in Coconut source)
    raise _eof_error(location, handle)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_eof)  #197 (line in Coconut source)


def _write(handle: T.Any, s: T.Any, location: str) -> Unit:  #201 (line in Coconut source)
    """Writes s to handle, right away if the handle is unbuffered."""  #202 (line in Coconut source)
    file = _file(handle, location)  #203 (line in Coconut source)
    file.write(s)  #204 (line in Coconut source)
    file.flush() if getattr(file, "write_through", False) else None  #205 (line in Coconut source)
    return ()  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #201 (line in Coconut source)


def putStr(s: str) -> IO[Unit]:  #209 (line in Coconut source)
    """
    putStr :: String -> IO ()
    """  #212 (line in Coconut source)
    return IO(lambda: (() if  #213 (line in Coconut source)
        (__coconut_none_coalesce_0__ := _builtins.print(  #214 (line in Coconut source)
            s, end="", flush=getattr(_sys.stdout, "write_through", False))) is None else __coconut_none_coalesce_0__))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStr)  #209 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def putChar(c: str) -> IO[Unit]:  #220 (line in Coconut source)
    """
    putChar :: Char -> IO ()
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(c)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putChar)  #220 (line in Coconut source)


def putStrLn(s: str) -> IO[Unit]:  #227 (line in Coconut source)
    """
    putStrLn :: String -> IO ()
    """  #230 (line in Coconut source)
    return IO(lambda: (() if  #231 (line in Coconut source)
        (__coconut_none_coalesce_1__ := _builtins.print(  #232 (line in Coconut source)
            s, flush=getattr(_sys.stdout, "write_through", False))) is None else __coconut_none_coalesce_1__))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStrLn)  #227 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def print(x: T.Any) -> IO[Unit]:  #238 (line in Coconut source)
    """
    print :: Show a => a -> IO ()
    -- print(x) is an IO action that prints show(x) (see repr for Python syntax)
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(show(x))  #243 (line in Coconut source)


# Input functions:

#: getChar :: IO Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(print)  #238 (line in Coconut source)


getChar: IO[str] = IO(lambda: _read_char(stdin, "hGetChar"))  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)

#: getLine :: IO String
getLine: IO[str] = IO(lambda: _read_line(stdin, "hGetLine"))  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)

#: getContents :: IO String
getContents: IO[str] = IO(lambda: _read_all(stdin, "hGetContents"))  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def interact(func: _coconut.typing.Callable[[str], str]) -> IO[Unit]:  #258 (line in Coconut source)
    """
    interact :: (String -> String) -> IO ()
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(getContents.__bind__)(_coconut_base_compose(func, (putStr, 0, False)))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interact)  #258 (line in Coconut source)


def readIO(s: str) -> IO[T.Any]:  #265 (line in Coconut source)
    """
    readIO :: Read a => String -> IO a
    """  #268 (line in Coconut source)
    return IO(lambda: read(s))  #269 (line in Coconut source)


#: readLn :: Read a => IO a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readIO)  #265 (line in Coconut source)


readLn: IO[T.Any] = getLine.__bind__(readIO)  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)


# Files:

FilePath = str  #278 (line in Coconut source)


def _read_file(path: str) -> str:  #281 (line in Coconut source)
    with open(path) as f:  #282 (line in Coconut source)
        return f.read()  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #281 (line in Coconut source)


def _write_file(path: str, text: str, mode: str) -> (_coconut.typing.Tuple[()]):  #286 (line in Coconut source)
    with open(path, mode) as f:  #287 (line in Coconut source)
        f.write(text)  #288 (line in Coconut source)
    return ()  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #286 (line in Coconut source)


def readFile(path: FilePath) -> IO[str]:  #292 (line in Coconut source)
    """
    readFile :: FilePath -> IO String
    """  #295 (line in Coconut source)
    return IO(lambda: _read_file(path))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #292 (line in Coconut source)


def writeFile(path: FilePath, text: str) -> IO[Unit]:  #299 (line in Coconut source)
    """
    writeFile :: FilePath -> String -> IO ()
    """  #302 (line in Coconut source)
    return IO(lambda: _write_file(path, text, "w"))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #299 (line in Coconut source)


def appendFile(path: FilePath, text: str) -> IO[Unit]:  #306 (line in Coconut source)
    """
    appendFile :: FilePath -> String -> IO ()
    """  #309 (line in Coconut source)
    return IO(lambda: _write_file(path, text, "a"))  #310 (line in Coconut source)


# Exceptions:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFile)  #306 (line in Coconut source)


IOError = OSError  #315 (line in Coconut source)


def _raise(err: BaseException) -> T.NoReturn:  #318 (line in Coconut source)
    raise err  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #318 (line in Coconut source)


def ioError(err: BaseException) -> IO[T.Any]:  #322 (line in Coconut source)
    """
    ioError :: IOError -> IO a
    """  #325 (line in Coconut source)
    return IO(lambda: _raise(err))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioError)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def userError(msg: str) -> BaseException:  #329 (line in Coconut source)
    """
    userError :: String -> IOError
    -- an OSError (shown as in GHC, "user error (msg)")
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(_UserIOError)(msg)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(userError)  #329 (line in Coconut source)


__all__ = [  #337 (line in Coconut source)
    "IO",  #338 (line in Coconut source)
    "asIO",  #339 (line in Coconut source)
    "unIO",  #340 (line in Coconut source)
    "unsafePerformIO",  #341 (line in Coconut source)
    "fixIO",  #342 (line in Coconut source)
    "runIO",  #343 (line in Coconut source)
    "putStr",  #344 (line in Coconut source)
    "putChar",  #345 (line in Coconut source)
    "putStrLn",  #346 (line in Coconut source)
    "print",  #347 (line in Coconut source)
    "getChar",  #348 (line in Coconut source)
    "getLine",  #349 (line in Coconut source)
    "getContents",  #350 (line in Coconut source)
    "interact",  #351 (line in Coconut source)
    "readIO",  #352 (line in Coconut source)
    "readLn",  #353 (line in Coconut source)
    "FilePath",  #354 (line in Coconut source)
    "readFile",  #355 (line in Coconut source)
    "writeFile",  #356 (line in Coconut source)
    "appendFile",  #357 (line in Coconut source)
    "IOError",  #358 (line in Coconut source)
    "ioError",  #359 (line in Coconut source)
    "userError"]  #360 (line in Coconut source)
