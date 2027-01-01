#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd327938f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Turtle/Shell.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Turtle.Shell (from the turtle package): a Shell is a stream of values, which
does some I/O to get each of them. In a do block, the rest of the block runs
for each value of a Shell:

    @do
    async def big_files(directory: str) -> Shell[str]:
        path = await ls(directory)
        size = await du(path)
        return pure(path) if size > MB(1) else empty

    unsafePerformIO(view(big_files("/tmp")))  # prints them, as it finds them

sh, fold, view, and the functions of Turtle.Prelude that take a Shell run it.

What a Shell is here is a function that gives each value to a step, which
answers whether it wants more of them. So limit(3, s) stops s after the third
value, where Haskell's goes on to the end of s without showing the rest.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)
from collections import deque as _deque  #22 (line in Coconut source)

from prelude.base.classes import Monadic  #24 (line in Coconut source)
from prelude.base.classes import asTypeOf  #24 (line in Coconut source)
from prelude.base.classes import liftA2  #24 (line in Coconut source)
from prelude.base.classes import liftIO  #24 (line in Coconut source)
from prelude.base.classes import mappend  #24 (line in Coconut source)
from prelude.base.classes import mempty  #24 (line in Coconut source)
from prelude.base.foldable import toList  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.io import asIO  #26 (line in Coconut source)
from prelude.base.io import unIO  #26 (line in Coconut source)
from prelude.base.show import showPrec  #27 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.Control.Foldl import Fold  #29 (line in Coconut source)
from prelude.Control.Foldl import FoldM  #29 (line in Coconut source)
from prelude.Control.Monad.Managed import Managed  #30 (line in Coconut source)
from prelude.Control.Monad.Managed import with_  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Shell(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], bool]], bool]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('feed',)  #33 (line in Coconut source)
        def __new__(cls, feed: '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], bool]], bool]'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def feed(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], bool]], bool]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Shell(_coconut.NamedTuple("Shell", [("feed", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], bool]], bool]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class Shell(_coconut_data_fields_Shell[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    newtype Shell a = Shell {_foldShell :: forall r . FoldShell a r -> IO r}
    -- feed(step), which does the I/O, gives step each of the values until it
    --  answers False, and then gives whether it never did
    -- a Monad, Alternative (s `alt` t has the values of both), MonadFail (which
    --  has no values), and Monoid (of each combination of the values)
    """  #40 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('feed',)  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        feed: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], bool]], bool]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (feed,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #33 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #33 (line in Coconut source)
        __iter_getitem__ = None  #33 (line in Coconut source)

    @staticmethod  #42 (line in Coconut source)
    def __pure__(x: T.Any) -> Shell[T.Any]:  #43 (line in Coconut source)
        return Shell(lambda step: step(x))  #43 (line in Coconut source)


    def __fmap__(  #45 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Shell[_coconut_typevar_B_0]:  #46 (line in Coconut source)
        return Shell(  #45 (line in Coconut source)
            lambda step: self.feed(_coconut_base_compose(func, (step, 0, False))))  #46 (line in Coconut source)


    def __bind__(  #49 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #50 (line in Coconut source)
        Shell[_coconut_typevar_B_1]]) -> Shell[_coconut_typevar_B_1]:  #49 (line in Coconut source)
        return Shell(  #49 (line in Coconut source)
            lambda step: self.feed(lambda x: asShell(func(x)).feed(step)))  #50 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __empty__() -> Shell[T.Any]:  #54 (line in Coconut source)
        return Shell(const(True))  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    def __fail__(_: str) -> Shell[T.Any]:  #57 (line in Coconut source)
        return Shell(const(True))  #57 (line in Coconut source)


    def __alt__(  #59 (line in Coconut source)
        self, other:  #60 (line in Coconut source)
        Shell[_coconut_typevar_B_2]) -> Shell[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #59 (line in Coconut source)
        return Shell(  #59 (line in Coconut source)
            lambda step: self.feed(step) and asShell(other).feed(step))  #60 (line in Coconut source)


    @staticmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __mempty__() -> Shell[T.Any]:  #64 (line in Coconut source)
        return _coconut_tail_call_of(Shell.__pure__)(mempty)  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __mappend__(self, other: Shell[T.Any]) -> Shell[T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #66 (line in Coconut source)
            mappend, self, asShell(other))  #67 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> Shell[T.Any]:  #71 (line in Coconut source)
        return Shell(lambda step: step(unIO(asIO(io))))  #71 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    def __using__(m: Managed[T.Any]) -> Shell[T.Any]:  #74 (line in Coconut source)
        return Shell(  #74 (line in Coconut source)
            lambda step: unIO(  #75 (line in Coconut source)
                with_(m, lambda x: IO(lambda: step(x)))))  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('feed',))  #74 (line in Coconut source)

_nothing_shell: Shell[T.Any] = Shell(const(True))  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def asShell(s: Shell[_coconut_typevar_A_1]) -> Shell[_coconut_typevar_A_1]:  #84 (line in Coconut source)
    """
    asShell :: Shell a -> Shell a
    -- resolves placeholders, like pure(x) and liftIO(io), to a Shell
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(s, _nothing_shell)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asShell)  #84 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #92 (line in Coconut source)

def _running(step: _coconut.typing.Callable[[_coconut_typevar_A_2], object], s: Shell[_coconut_typevar_A_2]) -> (_coconut.typing.Tuple[()]):  #92 (line in Coconut source)
    """Runs all of a Shell."""  #93 (line in Coconut source)

    def each(x: _coconut_typevar_A_2) -> bool:  #95 (line in Coconut source)
        step(x)  #96 (line in Coconut source)
        return True  #97 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(each, None, lambda: {"_coconut_typevar_A_2": lambda: _coconut_typevar_A_2, "bool": lambda: bool})  #95 (line in Coconut source)


    asShell(s).feed(each)  #99 (line in Coconut source)
    return ()  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #92 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def sh(s: Shell[T.Any]) -> IO[Unit]:  #103 (line in Coconut source)
    """
    sh :: MonadIO io => Shell a -> io ()
    -- runs it, for what it does rather than for its values
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO(lambda: _running(ident, s)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sh)  #103 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #111 (line in Coconut source)
# (the deque only ever has the newest state in it)
def _folded(step: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_A_3], _coconut_typevar_X_0], begin: _coconut_typevar_X_0, s: Shell[_coconut_typevar_A_3]) -> _coconut_typevar_X_0:  #111 (line in Coconut source)

    state: _deque[_coconut_typevar_X_0] = _deque([begin,], maxlen=1)  #113 (line in Coconut source)
    _running(lambda x: state.append(step(state[0], x)), s)  #114 (line in Coconut source)
    return state[0]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded)  #111 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def fold(s: Shell[_coconut_typevar_A_4], f: Fold[_coconut_typevar_A_4, _coconut_typevar_B_3]) -> IO[_coconut_typevar_B_3]:  #118 (line in Coconut source)
    """
    fold :: MonadIO io => Shell a -> Fold a b -> io b
    -- what a Fold from Control.Foldl gives for the values
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO(lambda: f.done(_folded(f.step, f.begin, s))))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #118 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def foldIO(s: Shell[_coconut_typevar_A_5], f: FoldM[_coconut_typevar_A_5, T.Any]) -> IO[T.Any]:  #126 (line in Coconut source)
    """foldIO :: MonadIO io => Shell a -> FoldM IO a r -> io r"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(  #128 (line in Coconut source)
        IO(lambda: unIO(f.done(_folded(lambda x, a: unIO(f.step(x, a)), unIO(f.begin), s)))))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldIO)  #126 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def reduce_(f: Fold[_coconut_typevar_A_6, _coconut_typevar_B_4], s: Shell[_coconut_typevar_A_6]) -> IO[_coconut_typevar_B_4]:  #133 (line in Coconut source)
    """reduce :: MonadIO io => Fold a b -> Shell a -> io b -- fold, the other way around (reduce is a built-in)"""  #134 (line in Coconut source)
    return _coconut_tail_call_of(fold)(s, f)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reduce_)  #133 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def view(s: Shell[T.Any]) -> IO[Unit]:  #138 (line in Coconut source)
    """view :: (MonadIO io, Show a) => Shell a -> io () -- prints the values"""  #139 (line in Coconut source)
    return _coconut_tail_call_of(sh)(asShell(s).__fmap__(lambda x: print(showPrec(0, x))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view)  #138 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #143 (line in Coconut source)

def select(xs: T.Any) -> Shell[T.Any]:  #143 (line in Coconut source)
    """
    select :: Foldable f => f a -> Shell a
    -- lazily, so xs can be infinite
    """  #147 (line in Coconut source)
    _coconut_where_values_0 = (  #149 (line in Coconut source)
        xs if (_coconut.isinstance)(xs, (list, tuple, range, str)) else reiterable(toList(xs)))  #150 (line in Coconut source)


    return Shell(lambda step: all(map(step, _coconut_where_values_0)))  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #143 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #154 (line in Coconut source)

def fromIO(io: IO[Maybe[_coconut_typevar_A_8]]) -> Shell[_coconut_typevar_A_8]:  #154 (line in Coconut source)
    """fromIO :: IO (Maybe a) -> Shell a -- what an action gives until it gives Nothing"""  #155 (line in Coconut source)
    return Shell(_asking(io))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIO)  #154 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #159 (line in Coconut source)

def _asking(io: IO[Maybe[_coconut_typevar_A_9]]) -> _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_9], bool]], bool]:  #159 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def feed(step: _coconut.typing.Callable[[_coconut_typevar_A_9], bool]) -> bool:  #160 (line in Coconut source)
        while True:  #160 (line in Coconut source)
            x = unIO(io)  #161 (line in Coconut source)
            if (isinstance)(x, Just):  #162 (line in Coconut source)
                if step(x.x):  #163 (line in Coconut source)
                    try:  #163 (line in Coconut source)
                        _coconut_tre_check_0 = feed is _coconut_recursive_func_0  #163 (line in Coconut source)
                    except _coconut.NameError:  #163 (line in Coconut source)
                        _coconut_tre_check_0 = False  #163 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #163 (line in Coconut source)
                        continue  #163 (line in Coconut source)
                    else:  #163 (line in Coconut source)
                        return _coconut_tail_call_of(feed)(step)  #163 (line in Coconut source)
                return False  #163 (line in Coconut source)
            return True  #164 (line in Coconut source)
            return None  #160 (line in Coconut source)

    _coconut_recursive_func_0 = feed  #160 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_9": lambda: _coconut_typevar_A_9, "bool": lambda: bool})  #160 (line in Coconut source)


    return feed  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #159 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #169 (line in Coconut source)

def scanning(  #169 (line in Coconut source)
    begin: _coconut_typevar_X_1,  #170 (line in Coconut source)
    step: _coconut.typing.Callable[[_coconut_typevar_X_1, _coconut_typevar_A_10], (_coconut.typing.Tuple[_coconut_typevar_X_1, _coconut.typing.Iterable[_coconut_typevar_B_5], bool])],  #171 (line in Coconut source)
    s: Shell[_coconut_typevar_A_10],  #172 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_X_1], _coconut.typing.Iterable[_coconut_typevar_B_5]]=const(())  #173 (line in Coconut source)
    ) -> Shell[_coconut_typevar_B_5]:  #174 (line in Coconut source)
    """
    A Shell made from another one with a state that each value changes, which
    starts afresh whenever the Shell runs: step gives the next state, the
    values to go on with, and whether to get any more of them, and done gives
    what's left at the end.
    """  #180 (line in Coconut source)

    def feed(out: _coconut.typing.Callable[[_coconut_typevar_B_5], bool]) -> bool:  #182 (line in Coconut source)
        # (these only ever have the newest state, and out's last answer)
        state: _deque[_coconut_typevar_X_1] = _deque([begin,], maxlen=1)  #184 (line in Coconut source)
        wanted: _deque[bool] = _deque([True,], maxlen=1)  #185 (line in Coconut source)

        def each(x: _coconut_typevar_A_10) -> bool:  #187 (line in Coconut source)
            after, found, more = step(state[0], x)  #188 (line in Coconut source)
            state.append(after)  # NOQA (a local list)  #189 (line in Coconut source)
            wanted.append(all(map(out, found)))  # NOQA (a local list)  #190 (line in Coconut source)
            return wanted[0] and more  #191 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(each, None, lambda: {"_coconut_typevar_A_10": lambda: _coconut_typevar_A_10, "bool": lambda: bool})  #187 (line in Coconut source)


        asShell(s).feed(each)  #193 (line in Coconut source)
        return wanted[0] and all(map(out, done(state[0])))  #194 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_B_5": lambda: _coconut_typevar_B_5, "bool": lambda: bool})  #182 (line in Coconut source)


    return Shell(feed)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanning)  #169 (line in Coconut source)


__all__ = [  #199 (line in Coconut source)
    "sh",  #200 (line in Coconut source)
    "Shell",  #201 (line in Coconut source)
    "asShell",  #202 (line in Coconut source)
    "fold",  #203 (line in Coconut source)
    "foldIO",  #204 (line in Coconut source)
    "reduce_",  #205 (line in Coconut source)
    "view",  #206 (line in Coconut source)
    "select",  #207 (line in Coconut source)
    "fromIO",  #208 (line in Coconut source)
    "scanning"]  #209 (line in Coconut source)
