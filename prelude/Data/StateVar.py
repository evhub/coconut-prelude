#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x343ce82a

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/Data/StateVar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.StateVar (the StateVar package): one way to read and write anything that holds a
value, whether it's an IORef, a TVar, or a setting of something outside the
program.

    from prelude.Data.StateVar import *
    from prelude.Data.StateVar import operator $=, operator $~

    ref = newIORef(1) |> unIO
    ref $= 5
    ref $~ (. + 1)
    get(ref)                                    # an IO of 6

    # the current directory, as a variable:
    here = makeStateVar(getCurrentDirectory, setCurrentDirectory)
    here $= "/tmp"

These are IO actions; use liftIO to do one in another monad. For a type of your own,
define __getVar__(self) and __setVar__(self, x), which return IO actions (and
__updateVar__(self, func), if it can do both at once).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #23 (line in Coconut source)

from prelude.base.instances import defines  #25 (line in Coconut source)
from prelude.base.instances import method  #25 (line in Coconut source)
from prelude.base.instances import noInstance  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.do_notation import do  #28 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #29 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #29 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #29 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #29 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #29 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #29 (line in Coconut source)
from prelude.Data.IORef import IORef  #37 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #37 (line in Coconut source)
from prelude.Data.IORef import readIORef  #37 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #37 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    GettableStateVar = _coconut.TypeAliasType("GettableStateVar", 'IO[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    GettableStateVar = _coconut_type_alias('GettableStateVar', 'IO[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #40 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_SettableStateVar(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_1], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #43 (line in Coconut source)
        __match_args__ = ('setter',)  #43 (line in Coconut source)
        def __new__(cls, setter: '_coconut.typing.Callable[[_coconut_typevar_A_1], IO[Unit]]'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def setter(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], IO[Unit]]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_SettableStateVar(_coconut.typing.NamedTuple("SettableStateVar", [("setter", '_coconut.typing.Callable[[_coconut_typevar_A_1], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class SettableStateVar(_coconut_data_fields_SettableStateVar[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #43 (line in Coconut source)
    """
    newtype SettableStateVar a = SettableStateVar (a -> IO ())
    -- something that can only be written to
    """  #47 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('setter',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        setter: _coconut.typing.Callable[[_coconut_typevar_A_1], IO[Unit]]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (setter,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __contramap__(  #49 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_1]) -> SettableStateVar[_coconut_typevar_B_0]:  #50 (line in Coconut source)
        return SettableStateVar(  #49 (line in Coconut source)
            _coconut_base_compose(func, (self.setter, 0, False)))  #50 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __setVar__(self, x: _coconut_typevar_A_1) -> IO[Unit]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(self.setter)(x)  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('setter',))  #53 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields_StateVar(_coconut.typing.Tuple['IO[_coconut_typevar_A_2]', '_coconut.typing.Callable[[_coconut_typevar_A_2], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #56 (line in Coconut source)
        __match_args__ = ('getter', 'setter')  #56 (line in Coconut source)
        def __new__(cls, getter: 'IO[_coconut_typevar_A_2]', setter: '_coconut.typing.Callable[[_coconut_typevar_A_2], IO[Unit]]'):  #56 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def getter(self) -> 'IO[_coconut_typevar_A_2]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def setter(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_2], IO[Unit]]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields_StateVar(_coconut.typing.NamedTuple("StateVar", [("getter", 'IO[_coconut_typevar_A_2]'), ("setter", '_coconut.typing.Callable[[_coconut_typevar_A_2], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class StateVar(_coconut_data_fields_StateVar[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #56 (line in Coconut source)
    """
    data StateVar a = StateVar (IO a) (a -> IO ())
    -- something that can be read and written to
    """  #60 (line in Coconut source)

    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('getter', 'setter')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        getter: IO[_coconut_typevar_A_2]  #56 (line in Coconut source)
        setter: _coconut.typing.Callable[[_coconut_typevar_A_2], IO[Unit]]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getter, setter,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    def __getVar__(self) -> IO[_coconut_typevar_A_2]:  #62 (line in Coconut source)
        return self.getter  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __setVar__(self, x: _coconut_typevar_A_2) -> IO[Unit]:  #64 (line in Coconut source)
        return _coconut_tail_call_of(self.setter)(x)  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getter', 'setter'))  #64 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #67 (line in Coconut source)

def makeGettableStateVar(getter: IO[_coconut_typevar_A_3]) -> GettableStateVar[_coconut_typevar_A_3]:  #67 (line in Coconut source)
    """
    makeGettableStateVar :: IO a -> GettableStateVar a
    -- something that can only be read, which is the same as an IO
    """  #71 (line in Coconut source)
    return getter  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeGettableStateVar)  #67 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #75 (line in Coconut source)

def makeSettableStateVar(setter: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[Unit]]) -> SettableStateVar[_coconut_typevar_A_4]:  #75 (line in Coconut source)
    """
    makeSettableStateVar :: (a -> IO ()) -> SettableStateVar a
    """  #78 (line in Coconut source)
    return SettableStateVar(setter)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSettableStateVar)  #75 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #82 (line in Coconut source)

def makeStateVar(getter: IO[_coconut_typevar_A_5], setter: _coconut.typing.Callable[[_coconut_typevar_A_5], IO[Unit]]) -> StateVar[_coconut_typevar_A_5]:  #82 (line in Coconut source)
    """
    makeStateVar :: IO a -> (a -> IO ()) -> StateVar a
    """  #85 (line in Coconut source)
    return StateVar(getter, setter)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeStateVar)  #82 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #89 (line in Coconut source)

def mapStateVar(write: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_A_6], read_: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_1], var: StateVar[_coconut_typevar_A_6]) -> StateVar[_coconut_typevar_B_1]:  #89 (line in Coconut source)
    """
    mapStateVar :: (b -> a) -> (a -> b) -> StateVar a -> StateVar b
    -- a variable that holds the same thing in another form
    """  #93 (line in Coconut source)
    return StateVar(var.getter.__fmap__(read_), _coconut_base_compose(write, (var.setter, 0, False)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapStateVar)  #89 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #97 (line in Coconut source)
    @_coconut.typing.overload  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def get(var: _coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]]) -> IO[_coconut_typevar_A_7]:  #97 (line in Coconut source)
        """
    get :: (HasGetter t a, MonadIO m) => t -> m a
    -- what a variable holds
    """  #97 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #104 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_0):  #104 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), IORef) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))), _coconut.typing.cast(StateVar[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))), _coconut.typing.cast(IORef[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))), _coconut.typing.cast(TVar[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))), _coconut.typing.cast(IO[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))), _coconut.typing.cast(STM[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #104 (line in Coconut source)
            ref = var  #104 (line in Coconut source)
            return readIORef(ref)  #104 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_1):  #105 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), TVar) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))), _coconut.typing.cast(StateVar[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))), _coconut.typing.cast(IORef[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))), _coconut.typing.cast(TVar[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))), _coconut.typing.cast(IO[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))), _coconut.typing.cast(STM[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
            _coconut_case_var_0 = var  #105 (line in Coconut source)
            return atomically(readTVar(_coconut_case_var_0))  #105 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_2):  #106 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), IO) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IO, _coconut.typing.cast(IO, None))), _coconut.typing.cast(StateVar[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IO, _coconut.typing.cast(IO, None))), _coconut.typing.cast(IORef[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IO, _coconut.typing.cast(IO, None))), _coconut.typing.cast(TVar[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IO, _coconut.typing.cast(IO, None))), _coconut.typing.cast(IO[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IO, _coconut.typing.cast(IO, None))), _coconut.typing.cast(STM[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
            _coconut_case_action_0 = var  #106 (line in Coconut source)
            return _coconut_case_action_0  #106 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(STM, _coconut.typing.cast(STM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_3):  #107 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), STM) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(STM, _coconut.typing.cast(STM, None))), _coconut.typing.cast(StateVar[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(STM, _coconut.typing.cast(STM, None))), _coconut.typing.cast(IORef[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(STM, _coconut.typing.cast(STM, None))), _coconut.typing.cast(TVar[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(STM, _coconut.typing.cast(STM, None))), _coconut.typing.cast(IO[_coconut_typevar_A_7], None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(STM, _coconut.typing.cast(STM, None))), _coconut.typing.cast(STM[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
            _coconut_case_action_1 = var  #107 (line in Coconut source)
            return atomically(_coconut_case_action_1)  #107 (line in Coconut source)
        if (defines)(var, "__getVar__"):  #108 (line in Coconut source)
            raise _coconut.NotImplementedError  #108 (line in Coconut source)
        raise _coconut.NotImplementedError  #109 (line in Coconut source)
    @_coconut.typing.overload  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def get(var: T.Any) -> IO[T.Any]:  #97 (line in Coconut source)
        """
    get :: (HasGetter t a, MonadIO m) => t -> m a
    -- what a variable holds
    """  #97 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #104 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_4):  #104 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), IORef) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #104 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), IORef) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), _coconut.instance_of(IORef, _coconut.typing.cast(IORef, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #104 (line in Coconut source)
            ref = var  #104 (line in Coconut source)
            return readIORef(ref)  #104 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_5):  #105 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), TVar) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), TVar) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), _coconut.instance_of(TVar, _coconut.typing.cast(TVar, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
            _coconut_case_var_0 = var  #105 (line in Coconut source)
            return atomically(readTVar(_coconut_case_var_0))  #105 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_6):  #106 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), IO) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(IO, _coconut.typing.cast(IO, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), IO) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), _coconut.instance_of(IO, _coconut.typing.cast(IO, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
            _coconut_case_action_0 = var  #106 (line in Coconut source)
            return _coconut_case_action_0  #106 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(STM, _coconut.typing.cast(STM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_7):  #107 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), STM) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(STM, _coconut.typing.cast(STM, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), STM) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[StateVar[_coconut_typevar_A_7], IORef[_coconut_typevar_A_7], TVar[_coconut_typevar_A_7], IO[_coconut_typevar_A_7], STM[_coconut_typevar_A_7]], None)), _coconut.instance_of(STM, _coconut.typing.cast(STM, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
            _coconut_case_action_1 = var  #107 (line in Coconut source)
            return atomically(_coconut_case_action_1)  #107 (line in Coconut source)
        _coconut_case_var_1 = var  #108 (line in Coconut source)
        if (defines)(_coconut_case_var_1, "__getVar__"):  #108 (line in Coconut source)
            raise _coconut.NotImplementedError  #108 (line in Coconut source)
        raise _coconut.NotImplementedError  #109 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def get(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    get :: (HasGetter t a, MonadIO m) => t -> m a
    -- what a variable holds
    """  #97 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params(('0 ref', '0 var', '0 action'))  #101 (line in Coconut source)
    def get(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    get :: (HasGetter t a, MonadIO m) => t -> m a
    -- what a variable holds
    """  #97 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ref" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ref")  #104 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, IORef):  #104 (line in Coconut source)
                    _coconut_match_set_name_ref = _coconut_match_temp_0  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #104 (line in Coconut source)

                return _coconut_tail_call_of(readIORef)(ref)  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("var" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("var")  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, TVar):  #105 (line in Coconut source)
                    _coconut_match_set_name_var = _coconut_match_temp_1  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                var = _coconut_match_set_name_var  #105 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(readTVar(var))  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("action" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("action")  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, IO):  #106 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_2  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                action = _coconut_match_set_name_action  #106 (line in Coconut source)

                return action  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("action" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("action")  #107 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, STM):  #107 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_3  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                action = _coconut_match_set_name_action  #107 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(action)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("var" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("var")  #108 (line in Coconut source)
                _coconut_match_set_name_var = _coconut_match_temp_4  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                var = _coconut_match_set_name_var  #108 (line in Coconut source)
                if (defines)(var, "__getVar__"):  #108 (line in Coconut source)

                    return _coconut_tail_call_of(method(var, "__getVar__"))()  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_0 = False  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("var" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("var")  #109 (line in Coconut source)
                _coconut_match_set_name_var = _coconut_match_temp_5  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                var = _coconut_match_set_name_var  #109 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasGetter", var)  #109 (line in Coconut source)



        if _coconut_match_check_0 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def get[A]:', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _set(var: T.Any, x: T.Any) -> IO[Unit]:  #112 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_8):  #114 (line in Coconut source)
            ref = var  #114 (line in Coconut source)
            return writeIORef(ref, x)  #114 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_9):  #115 (line in Coconut source)
            _coconut_case_var_2 = var  #115 (line in Coconut source)
            return atomically(writeTVar(_coconut_case_var_2, x))  #115 (line in Coconut source)
        _coconut_case_var_3 = var  #116 (line in Coconut source)
        _coconut_case_x_0 = x  #116 (line in Coconut source)
        if (defines)(_coconut_case_var_3, "__setVar__"):  #116 (line in Coconut source)
            return method(_coconut_case_var_3, "__setVar__")(_coconut_case_x_0)  #116 (line in Coconut source)
        _coconut_case_var_4 = _coconut_sentinel  #117 (line in Coconut source)
        return noInstance("HasSetter", _coconut_case_var_4)  #117 (line in Coconut source)


else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('0 var, x', {"var": 'T.Any', "x": 'T.Any', "return": 'IO[Unit]'})  #113 (line in Coconut source)
    def _set(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ref" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ref")  #114 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, IORef):  #114 (line in Coconut source)
                    _coconut_match_set_name_ref = _coconut_match_temp_6  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return _coconut_tail_call_of(writeIORef)(ref, x)  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("var" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("var")  #115 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, TVar):  #115 (line in Coconut source)
                    _coconut_match_set_name_var = _coconut_match_temp_8  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                var = _coconut_match_set_name_var  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(writeTVar(var, x))  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("var" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("var")  #116 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                _coconut_match_set_name_var = _coconut_match_temp_10  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                var = _coconut_match_set_name_var  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)
                if (defines)(var, "__setVar__"):  #116 (line in Coconut source)

                    return _coconut_tail_call_of(method(var, "__setVar__"))(x)  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_1 = False  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("var" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                _coconut_match_set_name_var = _coconut_match_args[0]  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                var = _coconut_match_set_name_var  #117 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasSetter", var)  #117 (line in Coconut source)



        if _coconut_match_check_1 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set:', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




if TYPE_CHECKING:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def _update(var: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[Unit]:  #120 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(IORef, _coconut.typing.cast(IORef, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_10):  #122 (line in Coconut source)
            ref = var  #122 (line in Coconut source)
            return atomicModifyIORef(ref, lambda x: (func(x), ()))  #122 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(TVar, _coconut.typing.cast(TVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.is_instance(var, _coconut_case_instance_11):  #123 (line in Coconut source)
            _coconut_case_var_5 = var  #123 (line in Coconut source)
            return atomically(modifyTVar(_coconut_case_var_5, func))  #123 (line in Coconut source)
        _coconut_case_var_6 = var  #124 (line in Coconut source)
        if (defines)(_coconut_case_var_6, "__updateVar__"):  #124 (line in Coconut source)
            return method(_coconut_case_var_6, "__updateVar__")(func)  #124 (line in Coconut source)
        _coconut_case_var_7 = _coconut_sentinel  #125 (line in Coconut source)
        return _get_and_set(_coconut_case_var_7, func)  #125 (line in Coconut source)


else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('0 var, func', {"var": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'IO[Unit]'})  #121 (line in Coconut source)
    def _update(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ref" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ref")  #122 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #122 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, IORef):  #122 (line in Coconut source)
                    _coconut_match_set_name_ref = _coconut_match_temp_12  #122 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_13  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #122 (line in Coconut source)
                func = _coconut_match_set_name_func  #122 (line in Coconut source)

                return _coconut_tail_call_of(atomicModifyIORef)(ref, lambda x: (func(x), ()))  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("var" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("var")  #123 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #123 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, TVar):  #123 (line in Coconut source)
                    _coconut_match_set_name_var = _coconut_match_temp_14  #123 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_15  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_2 = True  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                var = _coconut_match_set_name_var  #123 (line in Coconut source)
                func = _coconut_match_set_name_func  #123 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(modifyTVar(var, func))  #123 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("var" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("var")  #124 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #124 (line in Coconut source)
                _coconut_match_set_name_var = _coconut_match_temp_16  #124 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_17  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                var = _coconut_match_set_name_var  #124 (line in Coconut source)
                func = _coconut_match_set_name_func  #124 (line in Coconut source)
                if (defines)(var, "__updateVar__"):  #124 (line in Coconut source)

                    return _coconut_tail_call_of(method(var, "__updateVar__"))(func)  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_2 = False  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("var" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("var")  #125 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #125 (line in Coconut source)
                _coconut_match_set_name_var = _coconut_match_temp_18  #125 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_19  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                var = _coconut_match_set_name_var  #125 (line in Coconut source)
                func = _coconut_match_set_name_func  #125 (line in Coconut source)

                return _coconut_tail_call_of(_get_and_set)(var, func)  #125 (line in Coconut source)



        if _coconut_match_check_2 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _update:', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




@do  #128 (line in Coconut source)
async def _get_and_set(var: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[Unit]:  #129 (line in Coconut source)
    x = await get(var)  #130 (line in Coconut source)
    return _set(var, func(x))  #131 (line in Coconut source)





if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_and_set)  #128 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _coconut_op_U24_U3d(var: T.Any, x: T.Any) -> IO[Unit]:  #140 (line in Coconut source)
    """
    ($=) :: (HasSetter t a, MonadIO m) => t -> a -> m ()
    -- writes to a variable
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_set)(var, x)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U3d)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _coconut_op_U24_U3d_U21(var: T.Any, x: T.Any) -> IO[Unit]:  #148 (line in Coconut source)
    """
    ($=!) :: (HasSetter t a, MonadIO m) => t -> a -> m ()
    -- the same as $=, since arguments are already strict
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_set)(var, x)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U3d_U21)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _coconut_op_U24_U7e(var: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[Unit]:  #156 (line in Coconut source)
    """
    ($~) :: (HasUpdate t a b, MonadIO m) => t -> (a -> b) -> m ()
    -- writes func of what a variable holds to it, all at once for an IORef or a TVar
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_update)(var, func)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U7e)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _coconut_op_U24_U7e_U21(var: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO[Unit]:  #164 (line in Coconut source)
    """
    ($~!) :: (HasUpdate t a b, MonadIO m) => t -> (a -> b) -> m ()
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_update)(var, func)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U7e_U21)  #164 (line in Coconut source)


__all__ = [  #171 (line in Coconut source)
    "SettableStateVar",  #172 (line in Coconut source)
    "StateVar",  #173 (line in Coconut source)
    "makeGettableStateVar",  #174 (line in Coconut source)
    "makeSettableStateVar",  #175 (line in Coconut source)
    "makeStateVar",  #176 (line in Coconut source)
    "mapStateVar",  #177 (line in Coconut source)
    "get", "_coconut_op_U24_U3d", "_coconut_op_U24_U3d_U21", "_coconut_op_U24_U7e", "_coconut_op_U24_U7e_U21",  #178 (line in Coconut source)
    "GettableStateVar"]  #183 (line in Coconut source)
