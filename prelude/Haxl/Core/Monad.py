#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x158a15a6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Haxl/Core/Monad.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Monad: the GenHaxl monad, and how a computation goes on when it has
to wait for something.

A computation is run until it's done, or until all that's left of it is
waiting for IVars, where the results of requests will be put. The
Applicative's operator is what makes that worthwhile: if the first of two
computations is blocked, it goes on to run the second one anyway, so that the
requests of both are made together. A computation that is waiting for an IVar
is a job, which is kept in the IVar, and scheduled when it's filled (Haxl.Core.Run).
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

from prelude.base.classes import Monadic  #15 (line in Coconut source)
from prelude.base.classes import Mempty  #15 (line in Coconut source)
from prelude.base.classes import Polymorphic  #15 (line in Coconut source)
from prelude.base.classes import Pure  #15 (line in Coconut source)
from prelude.base.classes import asActionOf  #15 (line in Coconut source)
from prelude.base.classes import liftA2  #15 (line in Coconut source)
from prelude.base.classes import mappend  #15 (line in Coconut source)
from prelude.base.classes import mempty  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import unIO  #19 (line in Coconut source)
from prelude.base.show import show  #20 (line in Coconut source)
from prelude.base.trampoline import Bind  #21 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #23 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #24 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #24 (line in Coconut source)
from prelude.Data.IORef import IORef  #25 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #25 (line in Coconut source)
from prelude.Data.IORef import modifyIORef_  #25 (line in Coconut source)
from prelude.Data.IORef import newIORef  #25 (line in Coconut source)
from prelude.Data.IORef import readIORef  #25 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #25 (line in Coconut source)
from prelude.Haxl.Core.DataCache import DataCache  #28 (line in Coconut source)
from prelude.Haxl.Core.DataCache import filtered  #28 (line in Coconut source)
from prelude.Haxl.Core.DataCache import newDataCache  #28 (line in Coconut source)
from prelude.Haxl.Core.DataCache import showCache  #28 (line in Coconut source)
from prelude.Haxl.Core.DataSource import Computation  #29 (line in Coconut source)
from prelude.Haxl.Core.DataSource import DataSource  #29 (line in Coconut source)
from prelude.Haxl.Core.Exception import HaxlException  #30 (line in Coconut source)
from prelude.Haxl.Core.Exception import MonadFail  #30 (line in Coconut source)
from prelude.Haxl.Core.Exception import asHaxlException  #30 (line in Coconut source)
from prelude.Haxl.Core.Flags import Flags  #33 (line in Coconut source)
from prelude.Haxl.Core.Flags import ReportExceptionLabelStack  #33 (line in Coconut source)
from prelude.Haxl.Core.Flags import defaultFlags  #33 (line in Coconut source)
from prelude.Haxl.Core.Flags import testReportFlag  #33 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import ReqCountMap  #36 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import RequestStore  #36 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import emptyReqCounts  #36 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import noRequests  #36 (line in Coconut source)
from prelude.Haxl.Core.StateStore import StateStore  #39 (line in Coconut source)
from prelude.Haxl.Core.StateStore import stateEmpty  #39 (line in Coconut source)
from prelude.Haxl.Core.Stats import CallId  #40 (line in Coconut source)
from prelude.Haxl.Core.Stats import Profile  #40 (line in Coconut source)
from prelude.Haxl.Core.Stats import ProfileKey  #40 (line in Coconut source)
from prelude.Haxl.Core.Stats import ProfileLabel  #40 (line in Coconut source)
from prelude.Haxl.Core.Stats import Stats  #40 (line in Coconut source)
from prelude.Haxl.Core.Stats import emptyProfile  #40 (line in Coconut source)
from prelude.Haxl.Core.Stats import emptyStats  #40 (line in Coconut source)


# Results:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
class _coconut_union_ResultVal(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #48 (line in Coconut source)
    """
    data ResultVal a w
        = Ok a (Maybe w) | ThrowHaxl SomeException (Maybe w) | ThrowIO SomeException
    -- what an IVar holds: a result, or an exception, which either a computation
    --  threw, or something that it did in IO; and what was written on the way
    """  #54 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ResultVal[_coconut.typing.Any]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ResultVal[_coconut.typing.Any]]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('Ok', 'ThrowHaxl', 'ThrowIO')  #48 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ResultVal = _coconut.class_named(_coconut_py_str('ResultVal'))(_coconut_union_ResultVal)  #48 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields_Ok(_coconut.typing.Tuple['_coconut_typevar_A_0', 'Maybe[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __match_args__ = ('x', 'writes')  #55 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', writes: 'Maybe[T.Any]'):  #55 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def writes(self) -> 'Maybe[T.Any]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields_Ok(_coconut.NamedTuple("Ok", [("x", '_coconut_typevar_A_0'), ("writes", 'Maybe[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class Ok(_coconut_union_ResultVal[_coconut_typevar_A_0], _coconut_data_fields_Ok[_coconut_typevar_A_0], _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('x', 'writes')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        x: _coconut_typevar_A_0  #55 (line in Coconut source)
        writes: Maybe[T.Any]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, writes,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    def __new__(cls, x: _coconut_typevar_A_0, writes: Maybe[T.Any]=nothing):  #55 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (x, writes))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #55 (line in Coconut source)
        _field_defaults = {"writes": __new__.__defaults__[0]}  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'writes'))  #55 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields_ThrowHaxl(_coconut.typing.Tuple['BaseException', 'Maybe[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __match_args__ = ('exc', 'writes')  #56 (line in Coconut source)
        def __new__(cls, exc: 'BaseException', writes: 'Maybe[T.Any]') -> 'ThrowHaxl[_coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def exc(self) -> 'BaseException':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def writes(self) -> 'Maybe[T.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields_ThrowHaxl(_coconut.NamedTuple("ThrowHaxl", [("exc", 'BaseException'), ("writes", 'Maybe[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class ThrowHaxl(_coconut_union_ResultVal[_coconut_typevar_A_0], _coconut_data_fields_ThrowHaxl[_coconut_typevar_A_0], _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('exc', 'writes')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        exc: BaseException  #56 (line in Coconut source)
        writes: Maybe[T.Any]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc, writes,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls, exc: BaseException, writes: Maybe[T.Any]=nothing) -> 'ThrowHaxl[_coconut.typing.Any]':  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (exc, writes))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #56 (line in Coconut source)
        _field_defaults = {"writes": __new__.__defaults__[0]}  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc', 'writes'))  #56 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields_ThrowIO(_coconut.typing.Tuple['BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __match_args__ = ('exc',)  #57 (line in Coconut source)
        def __new__(cls, exc: 'BaseException') -> 'ThrowIO[_coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def exc(self) -> 'BaseException':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields_ThrowIO(_coconut.NamedTuple("ThrowIO", [("exc", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class ThrowIO(_coconut_union_ResultVal[_coconut_typevar_A_0], _coconut_data_fields_ThrowIO[_coconut_typevar_A_0], _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('exc',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        exc: BaseException  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #57 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    ResultVal: _coconut.typing.TypeAlias = _coconut.typing.Union[Ok[_coconut_typevar_A_0], ThrowHaxl[_coconut_typevar_A_0], ThrowIO[_coconut_typevar_A_0]]  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_ResultVal.__union_variants__ = (Ok, ThrowHaxl, ThrowIO)  #48 (line in Coconut source)
    _coconut_union_ResultVal.__union__ = _coconut_union_ResultVal  #48 (line in Coconut source)
    ResultVal = _coconut_union_ResultVal  #48 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #60 (line in Coconut source)
    def eitherToResult(result: Either[BaseException, _coconut_typevar_A_1]) -> ResultVal[_coconut_typevar_A_1]:  #60 (line in Coconut source)
        """
    eitherToResult :: Either SomeException a -> ResultVal a w
    """  #60 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #60 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #60 (line in Coconut source)
                pass  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                _coconut.match_must_be_total(result)  #60 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #65 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #65 (line in Coconut source)
            return Ok(x)  #65 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #66 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #66 (line in Coconut source)
            return ThrowHaxl(exc)  #66 (line in Coconut source)


        raise _coconut.NotImplementedError  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_match_params('1 result')  #60 (line in Coconut source)
    def eitherToResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """
    eitherToResult :: Either SomeException a -> ResultVal a w
    """  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #65 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #65 (line in Coconut source)
                        _coconut_match_check_0 = None  #65 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                x = _coconut_match_set_name_x  #65 (line in Coconut source)

                return Ok(x)  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #66 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_3[0]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #66 (line in Coconut source)
                        _coconut_match_check_0 = None  #66 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #66 (line in Coconut source)

                return ThrowHaxl(exc)  #66 (line in Coconut source)



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToResult[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def eitherToResultThrowIO(result: Either[BaseException, _coconut_typevar_A_2]) -> ResultVal[_coconut_typevar_A_2]:  #69 (line in Coconut source)
        """
    eitherToResultThrowIO :: Either SomeException a -> ResultVal a w
    -- where only HaxlExceptions are ones that a computation can catch
    """  #69 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #75 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #75 (line in Coconut source)
            if not (isinstance)(exc, HaxlException):  #75 (line in Coconut source)
                return ThrowIO(exc)  #75 (line in Coconut source)
        _coconut_case_result_0 = _coconut_sentinel  #76 (line in Coconut source)
        return eitherToResult(_coconut_case_result_0)  #76 (line in Coconut source)


else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('0 result')  #69 (line in Coconut source)
    def eitherToResultThrowIO(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    eitherToResultThrowIO :: Either SomeException a -> ResultVal a w
    -- where only HaxlExceptions are ones that a computation can catch
    """  #69 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_1:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #75 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_5[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #75 (line in Coconut source)
                        _coconut_match_check_1 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #75 (line in Coconut source)
                if not (isinstance)(exc, HaxlException):  #75 (line in Coconut source)

                    return ThrowIO(exc)  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut_match_check_1 = False  #75 (line in Coconut source)

        if not _coconut_match_check_1:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #76 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_6  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_1 = True  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                result = _coconut_match_set_name_result  #76 (line in Coconut source)

                return _coconut_tail_call_of(eitherToResult)(result)  #76 (line in Coconut source)



        if not _coconut_match_check_1:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToResultThrowIO[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #69 (line in Coconut source)




class Job(_coconut.NamedTuple("Job", [("env", 'Env'), ("action", 'GenHaxl[T.Any, T.Any, T.Any]'), ("result", 'IVar[T.Any]')])):  #79 (line in Coconut source)
    """A computation that was waiting for something, and where its result should go."""  #80 (line in Coconut source)


    #: jobs, as nested pairs: () or (job, jobs)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('env', 'action', 'result')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        env: Env  #79 (line in Coconut source)
        action: GenHaxl[T.Any, T.Any, T.Any]  #79 (line in Coconut source)
        result: IVar[T.Any]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env, action, result,) = _coconut.data_field_getters(3)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env', 'action', 'result'))  #79 (line in Coconut source)

if TYPE_CHECKING:  #84 (line in Coconut source)
    JobList = _coconut.TypeAliasType("JobList", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    JobList = _coconut_type_alias('JobList', 'T.Tuple[T.Any, ...]', _coconut.globals())  #84 (line in Coconut source)



def appendJobList(xs: JobList, ys: JobList) -> JobList:  #87 (line in Coconut source)
    """
    appendJobList :: JobList u w -> JobList u w -> JobList u w
    """  #90 (line in Coconut source)
    return xs if not ys else reduce(lambda rest, job: (job, rest), reversed(jobsOf(xs)), ys)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendJobList)  #87 (line in Coconut source)


def jobsOf(jobs: JobList) -> _coconut.typing.Sequence[Job]:  #94 (line in Coconut source)
    """The jobs in a JobList, first to last."""  #95 (line in Coconut source)
    return [*takewhile((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), (map)(_head, iterate(_tail, jobs))),]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jobsOf)  #94 (line in Coconut source)


def _head(jobs: JobList) -> T.Any:  #99 (line in Coconut source)
    return jobs[0] if jobs else None  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_head)  #99 (line in Coconut source)


def _tail(jobs: JobList) -> JobList:  #102 (line in Coconut source)
    return jobs[1] if jobs else jobs  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tail)  #102 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #105 (line in Coconut source)
if TYPE_CHECKING:  #105 (line in Coconut source)
    class _coconut_type_first_IVarContents(_coconut.type_first['IVarContents']): pass  # pyright: ignore[reportMissingTypeArgument]  #105 (line in Coconut source)
class _coconut_union_IVarContents(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_3]):  #105 (line in Coconut source)
    """
    data IVarContents u w a = IVarFull (ResultVal a w) | IVarEmpty (JobList u w)
    """  #108 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_IVarContents[_coconut.typing.Any]], ...]]'  #105 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IVarContents[_coconut.typing.Any]]]'  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        _coconut_union_variants = ('IVarFull', 'IVarEmpty')  #105 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IVarContents = _coconut.class_named(_coconut_py_str('IVarContents'))(_coconut_union_IVarContents)  #105 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    class _coconut_data_tuple_IVarFull(_coconut.typing.Tuple[_coconut.typing.Union['ResultVal[_coconut_typevar_A_3]', '_coconut_never_type_IVarContents']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #109 (line in Coconut source)
        pass  #109 (line in Coconut source)
    class _coconut_data_fields_IVarFull(_coconut_type_first_IVarContents, _coconut_data_tuple_IVarFull[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #109 (line in Coconut source)
        __match_args__ = ('result',)  #109 (line in Coconut source)
        def __new__(cls, result: 'ResultVal[_coconut_typevar_A_3]'):  #109 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def result(self) -> 'ResultVal[_coconut_typevar_A_3]':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    class _coconut_data_fields_IVarFull(_coconut.NamedTuple("IVarFull", [("result", 'ResultVal[_coconut_typevar_A_3]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #109 (line in Coconut source)
        __slots__ = ()  #109 (line in Coconut source)
class IVarFull(_coconut_union_IVarContents[_coconut_typevar_A_3], _coconut_data_fields_IVarFull[_coconut_typevar_A_3], _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('result',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        result: ResultVal[_coconut_typevar_A_3]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #109 (line in Coconut source)
if TYPE_CHECKING:  #110 (line in Coconut source)
    class _coconut_data_tuple_IVarEmpty(_coconut.typing.Tuple['JobList'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #110 (line in Coconut source)
        pass  #110 (line in Coconut source)
    class _coconut_data_fields_IVarEmpty(_coconut_type_first_IVarContents, _coconut_data_tuple_IVarEmpty[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #110 (line in Coconut source)
        __match_args__ = ('jobs',)  #110 (line in Coconut source)
        def __new__(cls, jobs: 'JobList') -> 'IVarEmpty[_coconut.typing.Any]':  #110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #110 (line in Coconut source)
        @_coconut.property  #110 (line in Coconut source)
        def jobs(self) -> 'JobList':  #110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    class _coconut_data_fields_IVarEmpty(_coconut.NamedTuple("IVarEmpty", [("jobs", 'JobList')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #110 (line in Coconut source)
        __slots__ = ()  #110 (line in Coconut source)
class IVarEmpty(_coconut_union_IVarContents[_coconut_typevar_A_3], _coconut_data_fields_IVarEmpty[_coconut_typevar_A_3], _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('jobs',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        jobs: JobList  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jobs,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jobs',))  #110 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    _coconut_never_type_IVarContents: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_IVarFull[_coconut.typing.Any], _coconut_data_tuple_IVarEmpty[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #105 (line in Coconut source)
    IVarContents: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_IVarContents, IVarFull[_coconut_typevar_A_3], IVarEmpty[_coconut_typevar_A_3]]  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    _coconut_union_IVarContents.__union_variants__ = (IVarFull, IVarEmpty)  #105 (line in Coconut source)
    _coconut_union_IVarContents.__union__ = _coconut_union_IVarContents  #105 (line in Coconut source)
    IVarContents = _coconut_union_IVarContents  #105 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #113 (line in Coconut source)
class IVar(_coconut.typing.Generic[_coconut_typevar_A_4]):  #113 (line in Coconut source)
    """
    newtype IVar u w a = IVar {ivarRef :: IORef (IVarContents u w a)}
    -- something that will have a value, and the jobs that are waiting for it
    """  #117 (line in Coconut source)
    __slots__ = ("contents",)  #118 (line in Coconut source)

    contents: IVarContents[_coconut_typevar_A_4]  #120 (line in Coconut source)

    def __init__(self, contents: IVarContents[_coconut_typevar_A_4]=IVarEmpty(())) -> None:  #122 (line in Coconut source)
        self.contents = contents  # NOQA (an IVar is mutable)  #123 (line in Coconut source)


    def fill(self, contents: IVarContents[_coconut_typevar_A_4]) -> Unit:  #125 (line in Coconut source)
        self.contents = contents  # NOQA (an IVar is mutable)  #126 (line in Coconut source)
        return ()  #127 (line in Coconut source)


    def __repr__(self) -> str:  #129 (line in Coconut source)
        return "<IVar>"  #129 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #129 (line in Coconut source)

if TYPE_CHECKING:  #132 (line in Coconut source)
    def _withJob(contents: IVarContents[T.Any], job: Job) -> IVarContents[T.Any]:  #132 (line in Coconut source)

        if _coconut.isinstance(contents, IVarEmpty):  #134 (line in Coconut source)
            jobs = contents.jobs  #134 (line in Coconut source)
            return IVarEmpty((job, jobs))  #134 (line in Coconut source)
        raise ValueError("addJob: not empty")  #136 (line in Coconut source)


else:  #132 (line in Coconut source)
    @_coconut_match_params('1 contents, job', {"contents": 'IVarContents[T.Any]', "job": 'Job', "return": 'IVarContents[T.Any]'})  #132 (line in Coconut source)
    def _withJob(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #132 (line in Coconut source)
        if not _coconut_match_check_2:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("job" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("job")  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, IVarEmpty):  #134 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is IVarEmpty and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, IVarEmpty, 'IVarEmpty', 1)  #134 (line in Coconut source)
                    _coconut_match_set_name_job = _coconut_match_temp_8  #134 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_jobs = _coconut_match_temp_9[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_2 = True  #134 (line in Coconut source)
            if _coconut_match_check_2:  #134 (line in Coconut source)
                jobs = _coconut_match_set_name_jobs  #134 (line in Coconut source)
                job = _coconut_match_set_name_job  #134 (line in Coconut source)

                return IVarEmpty((job, jobs))  #134 (line in Coconut source)

        if not _coconut_match_check_2:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2:  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_2 = True  #135 (line in Coconut source)
            if _coconut_match_check_2:  #135 (line in Coconut source)

                raise ValueError("addJob: not empty")  #136 (line in Coconut source)



        if _coconut_match_check_2 is False:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _withJob', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)




@_coconut_tco  #139 (line in Coconut source)
def addJob(e: Env, action: GenHaxl, result: IVar[T.Any], ivar: IVar[T.Any]) -> Unit:  #139 (line in Coconut source)
    """Makes a computation go on when ivar is full, and put what it results in into another one."""  #140 (line in Coconut source)
    return _coconut_tail_call_of(ivar.fill)(_withJob(ivar.contents, Job(e, action, result)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addJob)  #139 (line in Coconut source)


def putIVar(ivar: IVar[T.Any], result: ResultVal[T.Any], e: Env) -> Unit:  #144 (line in Coconut source)
    """
    putIVar :: IVar u w a -> ResultVal a w -> Env u w -> IO ()
    -- fills it, unless it's full already, and schedules what was waiting for it
    """  #148 (line in Coconut source)
    _coconut_case_match_to_0 = ivar.contents  #149 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #150 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_match_set_name_jobs = _coconut.unmatched  #150 (line in Coconut source)
        jobs = _coconut.unmatched  #150 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, IVarEmpty):  #150 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is IVarEmpty and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, IVarEmpty, 'IVarEmpty', 1)  #150 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #150 (line in Coconut source)
            _coconut_match_set_name_jobs = _coconut_match_temp_10[0]  #150 (line in Coconut source)
            _coconut_case_match_check_0 = True  #150 (line in Coconut source)
    if _coconut_case_match_check_0:  #150 (line in Coconut source)
        jobs = _coconut_match_set_name_jobs  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
        ivar.fill(IVarFull(result))  #151 (line in Coconut source)
        modifyRef(e.runQueueRef, _coconut_partial(appendJobList, jobs))  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
        pass  #154 (line in Coconut source)
    return ()  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putIVar)  #144 (line in Coconut source)


class CompleteReq(_coconut.NamedTuple("CompleteReq", [("result", 'ResultVal[T.Any]'), ("ivar", 'IVar[T.Any]')])):  #158 (line in Coconut source)
    """A request that has been fetched, and the IVar that's to have its result."""  #159 (line in Coconut source)


    # Environments:


    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('result', 'ivar')  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        result: ResultVal[T.Any]  #158 (line in Coconut source)
        ivar: IVar[T.Any]  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, ivar,) = _coconut.data_field_getters(2)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'ivar'))  #158 (line in Coconut source)

class ProfileCurrent(_coconut.NamedTuple("ProfileCurrent", [("profCurrentKey", 'ProfileKey'), ("profLabelStack", '_coconut.typing.Sequence[ProfileLabel]')])):  #165 (line in Coconut source)
    """
    data ProfileCurrent
    -- the labels that a computation is in, innermost first
    """  #169 (line in Coconut source)


    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('profCurrentKey', 'profLabelStack')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        profCurrentKey: ProfileKey  #165 (line in Coconut source)
        profLabelStack: _coconut.typing.Sequence[ProfileLabel]  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profCurrentKey, profLabelStack,) = _coconut.data_field_getters(2)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profCurrentKey', 'profLabelStack'))  #165 (line in Coconut source)

class DataCacheItem(_coconut.NamedTuple("DataCacheItem", [("ivar", 'IVar[T.Any]'), ("callId", 'CallId')])):  #172 (line in Coconut source)
    """
    data DataCacheItem u w a = DataCacheItem (IVar u w a) CallId
    """  #175 (line in Coconut source)


    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('ivar', 'callId')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        ivar: IVar[T.Any]  #172 (line in Coconut source)
        callId: CallId  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ivar, callId,) = _coconut.data_field_getters(2)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ivar', 'callId'))  #172 (line in Coconut source)

class DataCacheLookup(_coconut.NamedTuple("DataCacheLookup", [("lookup", '_coconut.typing.Callable[[T.Any], IO[Maybe[ResultVal[T.Any]]]]')])):  #178 (line in Coconut source)
    """
    newtype DataCacheLookup w
    -- somewhere else to look for a request's result, before fetching it
    """  #182 (line in Coconut source)


    #: the cache of requests, and the one of memoized computations
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('lookup',)  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        lookup: _coconut.typing.Callable[[T.Any], IO[Maybe[ResultVal[T.Any]]]]  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lookup,) = _coconut.data_field_getters(1)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lookup',))  #178 (line in Coconut source)

if TYPE_CHECKING:  #186 (line in Coconut source)
    Caches = _coconut.TypeAliasType("Caches", '(_coconut.typing.Tuple[DataCache, DataCache])')  # type: _coconut.typing.TypeAlias  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    Caches = _coconut_type_alias('Caches', '(_coconut.typing.Tuple[DataCache, DataCache])', _coconut.globals())  #186 (line in Coconut source)



_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #189 (line in Coconut source)
if TYPE_CHECKING:  #189 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.typing.Tuple['DataCache', 'DataCache', 'CallId', 'Flags', '_coconut_typevar_U_0', 'IORef[Stats]', 'IORef[int]', 'IORef[CallId]', 'ProfileCurrent', 'IORef[Profile]', 'StateStore', 'IORef[RequestStore]', 'IORef[JobList]', 'IORef[ReqCountMap]', 'TVar[T.Any]', 'IORef[_coconut_typevar_W_0]', 'IORef[_coconut_typevar_W_0]', 'Maybe[DataCacheLookup]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_U_0, _coconut_typevar_W_0]):  #189 (line in Coconut source)
        __match_args__ = ('dataCache', 'memoCache', 'memoKey', 'flags', 'userEnv', 'statsRef', 'statsBatchIdRef', 'callIdRef', 'profCurrent', 'profRef', 'states', 'reqStoreRef', 'runQueueRef', 'submittedReqsRef', 'completions', 'writeLogsRef', 'writeLogsRefNoMemo', 'dataCacheFetchFallback')  #189 (line in Coconut source)
        def __new__(cls,  #189 (line in Coconut source)
            dataCache: 'DataCache',  #190 (line in Coconut source)
            memoCache: 'DataCache',  #191 (line in Coconut source)
            memoKey: 'CallId',  #192 (line in Coconut source)
            flags: 'Flags',  #193 (line in Coconut source)
            userEnv: '_coconut_typevar_U_0',  #194 (line in Coconut source)
            statsRef: 'IORef[Stats]',  #195 (line in Coconut source)
            statsBatchIdRef: 'IORef[int]',  #196 (line in Coconut source)
            callIdRef: 'IORef[CallId]',  #197 (line in Coconut source)
            profCurrent: 'ProfileCurrent',  #198 (line in Coconut source)
            profRef: 'IORef[Profile]',  #199 (line in Coconut source)
            states: 'StateStore',  #200 (line in Coconut source)
            reqStoreRef: 'IORef[RequestStore]',  #201 (line in Coconut source)
            runQueueRef: 'IORef[JobList]',  #202 (line in Coconut source)
            submittedReqsRef: 'IORef[ReqCountMap]',  #203 (line in Coconut source)
            completions: 'TVar[T.Any]',  #204 (line in Coconut source)
            writeLogsRef: 'IORef[_coconut_typevar_W_0]',  #205 (line in Coconut source)
            writeLogsRefNoMemo: 'IORef[_coconut_typevar_W_0]',  #206 (line in Coconut source)
            dataCacheFetchFallback: 'Maybe[DataCacheLookup]'):  #207 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def dataCache(self) -> 'DataCache':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def memoCache(self) -> 'DataCache':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def memoKey(self) -> 'CallId':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def flags(self) -> 'Flags':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def userEnv(self) -> '_coconut_typevar_U_0':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def statsRef(self) -> 'IORef[Stats]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def statsBatchIdRef(self) -> 'IORef[int]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def callIdRef(self) -> 'IORef[CallId]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def profCurrent(self) -> 'ProfileCurrent':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def profRef(self) -> 'IORef[Profile]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def states(self) -> 'StateStore':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def reqStoreRef(self) -> 'IORef[RequestStore]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def runQueueRef(self) -> 'IORef[JobList]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def submittedReqsRef(self) -> 'IORef[ReqCountMap]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def completions(self) -> 'TVar[T.Any]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def writeLogsRef(self) -> 'IORef[_coconut_typevar_W_0]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def writeLogsRefNoMemo(self) -> 'IORef[_coconut_typevar_W_0]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def dataCacheFetchFallback(self) -> 'Maybe[DataCacheLookup]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    class _coconut_data_fields_Env(_coconut.NamedTuple("Env", [("dataCache", 'DataCache'), ("memoCache", 'DataCache'), ("memoKey", 'CallId'), ("flags", 'Flags'), ("userEnv", '_coconut_typevar_U_0'), ("statsRef", 'IORef[Stats]'), ("statsBatchIdRef", 'IORef[int]'), ("callIdRef", 'IORef[CallId]'), ("profCurrent", 'ProfileCurrent'), ("profRef", 'IORef[Profile]'), ("states", 'StateStore'), ("reqStoreRef", 'IORef[RequestStore]'), ("runQueueRef", 'IORef[JobList]'), ("submittedReqsRef", 'IORef[ReqCountMap]'), ("completions", 'TVar[T.Any]'), ("writeLogsRef", 'IORef[_coconut_typevar_W_0]'), ("writeLogsRefNoMemo", 'IORef[_coconut_typevar_W_0]'), ("dataCacheFetchFallback", 'Maybe[DataCacheLookup]')]), _coconut.typing.Generic[_coconut_typevar_U_0, _coconut_typevar_W_0]):  #189 (line in Coconut source)
        __slots__ = ()  #189 (line in Coconut source)
class Env(_coconut_data_fields_Env[_coconut_typevar_U_0, _coconut_typevar_W_0], _coconut.typing.Generic[_coconut_typevar_U_0, _coconut_typevar_W_0]):  #189 (line in Coconut source)
    """
    data Env u w
    -- what a computation runs in, where u is the type of what you choose to have
    --  in it (userEnv), and w that of what it can write (tellWrite)
    """  #213 (line in Coconut source)

    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('dataCache', 'memoCache', 'memoKey', 'flags', 'userEnv', 'statsRef', 'statsBatchIdRef', 'callIdRef', 'profCurrent', 'profRef', 'states', 'reqStoreRef', 'runQueueRef', 'submittedReqsRef', 'completions', 'writeLogsRef', 'writeLogsRefNoMemo', 'dataCacheFetchFallback')  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        dataCache: DataCache  #189 (line in Coconut source)
        memoCache: DataCache  #189 (line in Coconut source)
        memoKey: CallId  #189 (line in Coconut source)
        flags: Flags  #189 (line in Coconut source)
        userEnv: _coconut_typevar_U_0  #189 (line in Coconut source)
        statsRef: IORef[Stats]  #189 (line in Coconut source)
        statsBatchIdRef: IORef[int]  #189 (line in Coconut source)
        callIdRef: IORef[CallId]  #189 (line in Coconut source)
        profCurrent: ProfileCurrent  #189 (line in Coconut source)
        profRef: IORef[Profile]  #189 (line in Coconut source)
        states: StateStore  #189 (line in Coconut source)
        reqStoreRef: IORef[RequestStore]  #189 (line in Coconut source)
        runQueueRef: IORef[JobList]  #189 (line in Coconut source)
        submittedReqsRef: IORef[ReqCountMap]  #189 (line in Coconut source)
        completions: TVar[T.Any]  #189 (line in Coconut source)
        writeLogsRef: IORef[_coconut_typevar_W_0]  #189 (line in Coconut source)
        writeLogsRefNoMemo: IORef[_coconut_typevar_W_0]  #189 (line in Coconut source)
        dataCacheFetchFallback: Maybe[DataCacheLookup]  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dataCache, memoCache, memoKey, flags, userEnv, statsRef, statsBatchIdRef, callIdRef, profCurrent, profRef, states, reqStoreRef, runQueueRef, submittedReqsRef, completions, writeLogsRef, writeLogsRefNoMemo, dataCacheFetchFallback,) = _coconut.data_field_getters(18)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)

    @_coconut_tco  #215 (line in Coconut source)
    def with_(self, **changes: T.Any) -> Env[_coconut_typevar_U_0, _coconut_typevar_W_0]:  #215 (line in Coconut source)
        """The same environment, with some of its fields changed (env{flags = ...})."""  #216 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(**changes)  # type: ignore  #217 (line in Coconut source)


    def __repr__(self) -> str:  #219 (line in Coconut source)
        return f"<Env of {self.userEnv!r}>"  #219 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dataCache', 'memoCache', 'memoKey', 'flags', 'userEnv', 'statsRef', 'statsBatchIdRef', 'callIdRef', 'profCurrent', 'profRef', 'states', 'reqStoreRef', 'runQueueRef', 'submittedReqsRef', 'completions', 'writeLogsRef', 'writeLogsRefNoMemo', 'dataCacheFetchFallback'))  #219 (line in Coconut source)

def caches(e: Env[T.Any, T.Any]) -> Caches:  #222 (line in Coconut source)
    """
    caches :: Env u w -> Caches u w
    -- for initEnvWithData, for a new environment that remembers what this one does
    """  #226 (line in Coconut source)
    return (e.dataCache, e.memoCache)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(caches)  #222 (line in Coconut source)


def _nextId(cache: DataCache) -> CallId:  #230 (line in Coconut source)
    return max((entry.item.callId + 1 for entry in cache.table.values()), default=0)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nextId)  #230 (line in Coconut source)


_coconut_typevar_U_1 = _coconut.typing.TypeVar("_coconut_typevar_U_1", infer_variance=True)  #235 (line in Coconut source)

@do  #234 (line in Coconut source)
@_coconut_lazy_annotated  #235 (line in Coconut source)
async def initEnvWithData(  #235 (line in Coconut source)
    states: StateStore,  #236 (line in Coconut source)
    userEnv: _coconut_typevar_U_1,  #237 (line in Coconut source)
    cached: Caches  #238 (line in Coconut source)
    ) -> IO[Env[_coconut_typevar_U_1, T.Any]]:  #239 (line in Coconut source)
    """
    initEnvWithData :: Monoid w => StateStore -> u -> Caches u w -> IO (Env u w)
    """  #242 (line in Coconut source)
    dataCache, memoCache = cached  #243 (line in Coconut source)
    statsRef = await newIORef(emptyStats)  #244 (line in Coconut source)
    statsBatchIdRef = await newIORef(0)  #245 (line in Coconut source)
    callIdRef = await newIORef(max(_nextId(dataCache), _nextId(memoCache)))  #246 (line in Coconut source)
    profRef = await newIORef(emptyProfile)  #247 (line in Coconut source)
    reqStoreRef = await newIORef(noRequests)  #248 (line in Coconut source)
    runQueueRef: IORef[JobList] = await newIORef(())  #249 (line in Coconut source)
    submittedReqsRef = await newIORef(emptyReqCounts)  #250 (line in Coconut source)
    completions: TVar[T.Any] = await newTVarIO(())  #251 (line in Coconut source)
    writeLogsRef: IORef[T.Any] = await newIORef(mempty)  #252 (line in Coconut source)
    writeLogsRefNoMemo: IORef[T.Any] = await newIORef(mempty)  #253 (line in Coconut source)
    return pure(Env(  #254 (line in Coconut source)
        dataCache=dataCache,  #255 (line in Coconut source)
        memoCache=memoCache,  #256 (line in Coconut source)
        memoKey=-1,  #257 (line in Coconut source)
        flags=defaultFlags,  #258 (line in Coconut source)
        userEnv=userEnv,  #259 (line in Coconut source)
        statsRef=statsRef,  #260 (line in Coconut source)
        statsBatchIdRef=statsBatchIdRef,  #261 (line in Coconut source)
        callIdRef=callIdRef,  #262 (line in Coconut source)
        profCurrent=ProfileCurrent(0, ("MAIN",)),  #263 (line in Coconut source)
        profRef=profRef,  #264 (line in Coconut source)
        states=states,  #265 (line in Coconut source)
        reqStoreRef=reqStoreRef,  #266 (line in Coconut source)
        runQueueRef=runQueueRef,  #267 (line in Coconut source)
        submittedReqsRef=submittedReqsRef,  #268 (line in Coconut source)
        completions=completions,  #269 (line in Coconut source)
        writeLogsRef=writeLogsRef,  #270 (line in Coconut source)
        writeLogsRefNoMemo=writeLogsRefNoMemo,  #271 (line in Coconut source)
        dataCacheFetchFallback=nothing))  #272 (line in Coconut source)



_coconut_typevar_U_2 = _coconut.typing.TypeVar("_coconut_typevar_U_2", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def initEnv(states: StateStore, userEnv: _coconut_typevar_U_2) -> IO[Env[_coconut_typevar_U_2, T.Any]]:  #276 (line in Coconut source)
    """
    initEnv :: Monoid w => StateStore -> u -> IO (Env u w)
    -- a new environment, given the states of the data sources, and whatever you
    --  want to have in it
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: unIO(initEnvWithData(states, userEnv, (newDataCache(), newDataCache()))))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initEnv)  #276 (line in Coconut source)


_coconut_typevar_U_3 = _coconut.typing.TypeVar("_coconut_typevar_U_3", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def emptyEnv(userEnv: _coconut_typevar_U_3) -> IO[Env[_coconut_typevar_U_3, T.Any]]:  #285 (line in Coconut source)
    """
    emptyEnv :: Monoid w => u -> IO (Env u w)
    -- an environment with no data sources
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(initEnv)(stateEmpty, userEnv)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyEnv)  #285 (line in Coconut source)


def _isFull(item: DataCacheItem) -> bool:  #293 (line in Coconut source)
    return (_coconut.isinstance)(item.ivar.contents, IVarFull)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isFull)  #293 (line in Coconut source)


_coconut_typevar_U_4 = _coconut.typing.TypeVar("_coconut_typevar_U_4", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #297 (line in Coconut source)

@do  #296 (line in Coconut source)
@_coconut_lazy_annotated  #297 (line in Coconut source)
async def sanitizeEnv(e: Env[_coconut_typevar_U_4, _coconut_typevar_W_1]) -> IO[Env[_coconut_typevar_U_4, _coconut_typevar_W_1]]:  #297 (line in Coconut source)
    """
    sanitizeEnv :: Env u w -> IO (Env u w)
    -- an environment that can still be used after an exception has stopped a
    --  computation in the middle of fetching: what wasn't finished is forgotten
    """  #302 (line in Coconut source)
    reqStoreRef = await newIORef(noRequests)  #303 (line in Coconut source)
    runQueueRef: IORef[JobList] = await newIORef(())  #304 (line in Coconut source)
    submittedReqsRef = await newIORef(emptyReqCounts)  #305 (line in Coconut source)
    completions: TVar[T.Any] = await newTVarIO(())  #306 (line in Coconut source)
    return pure(e.with_(  #307 (line in Coconut source)
        dataCache=filtered(_isFull, e.dataCache),  #308 (line in Coconut source)
        memoCache=filtered(_isFull, e.memoCache),  #309 (line in Coconut source)
        reqStoreRef=reqStoreRef,  #310 (line in Coconut source)
        runQueueRef=runQueueRef,  #311 (line in Coconut source)
        submittedReqsRef=submittedReqsRef,  #312 (line in Coconut source)
        completions=completions))  #313 (line in Coconut source)



_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def readRef(ref: IORef[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #317 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(readIORef(ref))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readRef)  #317 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def writeRef(ref: IORef[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> Unit:  #320 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(writeIORef(ref, x))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeRef)  #320 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def modifyRef(ref: IORef[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_A_7]) -> Unit:  #323 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(modifyIORef_(ref, func))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyRef)  #323 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def atomicModifyRef(ref: IORef[_coconut_typevar_A_8], func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8]) -> Unit:  #326 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomicModifyIORef_(ref, lambda x: (func(x), ())))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomicModifyRef)  #326 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def nextId(ref: IORef[int]) -> int:  #330 (line in Coconut source)
    """The next of a sequence of numbers."""  #331 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomicModifyIORef_(ref, lambda x: (x + 1, x + 1)))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextId)  #330 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def nextCallId(e: Env[T.Any, T.Any]) -> CallId:  #335 (line in Coconut source)
    return _coconut_tail_call_of(nextId)(e.callIdRef)  #335 (line in Coconut source)


# The monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextCallId)  #335 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #341 (line in Coconut source)
if TYPE_CHECKING:  #341 (line in Coconut source)
    class _coconut_type_first_Result(_coconut.type_first['Result']): pass  # pyright: ignore[reportMissingTypeArgument]  #341 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_9]):  #341 (line in Coconut source)
    """
    data Result u w a = Done a | Throw SomeException | Blocked (IVar u w b) (Cont u w a)
    -- how far a computation got: it's done, it has thrown an exception, or it can go
    --  on with the rest of it once there's something in an IVar. Raised is an
    --  exception of IO (or of a pure function), which only stops at runHaxl, and
    --  Enter runs a computation in another environment, and gives what that
    --  results in to a function
    """  #349 (line in Coconut source)
    __slots__ = ()  #341 (line in Coconut source)
    if TYPE_CHECKING:  #341 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #341 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #341 (line in Coconut source)
    else:  #341 (line in Coconut source)
        _coconut_union_variants = ('Done', 'Throw', 'Raised', 'Blocked', 'Enter')  #341 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #341 (line in Coconut source)
if TYPE_CHECKING:  #350 (line in Coconut source)
    class _coconut_data_tuple_Done(_coconut.typing.Tuple['_coconut_typevar_A_9'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #350 (line in Coconut source)
        pass  #350 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut_type_first_Result, _coconut_data_tuple_Done[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #350 (line in Coconut source)
        __match_args__ = ('x',)  #350 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_9'):  #350 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #350 (line in Coconut source)
        @_coconut.property  #350 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_9':  #350 (line in Coconut source)
            raise _coconut.NotImplementedError()  #350 (line in Coconut source)
else:  #350 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.NamedTuple("Done", [("x", '_coconut_typevar_A_9')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #350 (line in Coconut source)
        __slots__ = ()  #350 (line in Coconut source)
class Done(_coconut_union_Result[_coconut_typevar_A_9], _coconut_data_fields_Done[_coconut_typevar_A_9], _coconut.union_variant):  #350 (line in Coconut source)
    __slots__ = ()  #350 (line in Coconut source)
    _coconut_is_data = True  #350 (line in Coconut source)
    __match_args__ = ('x',)  #350 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #350 (line in Coconut source)
    def __eq__(self, other):  #350 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #350 (line in Coconut source)
    def __hash__(self):  #350 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #350 (line in Coconut source)
    if not TYPE_CHECKING:  #350 (line in Coconut source)
        x: _coconut_typevar_A_9  #350 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #350 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #350 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #350 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #350 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #350 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #350 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #350 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #350 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #350 (line in Coconut source)
if TYPE_CHECKING:  #351 (line in Coconut source)
    class _coconut_data_tuple_Throw(_coconut.typing.Tuple['BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #351 (line in Coconut source)
        pass  #351 (line in Coconut source)
    class _coconut_data_fields_Throw(_coconut_type_first_Result, _coconut_data_tuple_Throw[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #351 (line in Coconut source)
        __match_args__ = ('exc',)  #351 (line in Coconut source)
        def __new__(cls, exc: 'BaseException') -> 'Throw[_coconut.typing.Any]':  #351 (line in Coconut source)
            raise _coconut.NotImplementedError()  #351 (line in Coconut source)
        @_coconut.property  #351 (line in Coconut source)
        def exc(self) -> 'BaseException':  #351 (line in Coconut source)
            raise _coconut.NotImplementedError()  #351 (line in Coconut source)
else:  #351 (line in Coconut source)
    class _coconut_data_fields_Throw(_coconut.NamedTuple("Throw", [("exc", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #351 (line in Coconut source)
        __slots__ = ()  #351 (line in Coconut source)
class Throw(_coconut_union_Result[_coconut_typevar_A_9], _coconut_data_fields_Throw[_coconut_typevar_A_9], _coconut.union_variant):  #351 (line in Coconut source)
    __slots__ = ()  #351 (line in Coconut source)
    _coconut_is_data = True  #351 (line in Coconut source)
    __match_args__ = ('exc',)  #351 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #351 (line in Coconut source)
    def __eq__(self, other):  #351 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #351 (line in Coconut source)
    def __hash__(self):  #351 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #351 (line in Coconut source)
    if not TYPE_CHECKING:  #351 (line in Coconut source)
        exc: BaseException  #351 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #351 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #351 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #351 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #351 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #351 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #351 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #351 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #351 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #351 (line in Coconut source)
if TYPE_CHECKING:  #352 (line in Coconut source)
    class _coconut_data_tuple_Raised(_coconut.typing.Tuple['BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #352 (line in Coconut source)
        pass  #352 (line in Coconut source)
    class _coconut_data_fields_Raised(_coconut_type_first_Result, _coconut_data_tuple_Raised[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #352 (line in Coconut source)
        __match_args__ = ('exc',)  #352 (line in Coconut source)
        def __new__(cls, exc: 'BaseException') -> 'Raised[_coconut.typing.Any]':  #352 (line in Coconut source)
            raise _coconut.NotImplementedError()  #352 (line in Coconut source)
        @_coconut.property  #352 (line in Coconut source)
        def exc(self) -> 'BaseException':  #352 (line in Coconut source)
            raise _coconut.NotImplementedError()  #352 (line in Coconut source)
else:  #352 (line in Coconut source)
    class _coconut_data_fields_Raised(_coconut.NamedTuple("Raised", [("exc", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #352 (line in Coconut source)
        __slots__ = ()  #352 (line in Coconut source)
class Raised(_coconut_union_Result[_coconut_typevar_A_9], _coconut_data_fields_Raised[_coconut_typevar_A_9], _coconut.union_variant):  #352 (line in Coconut source)
    __slots__ = ()  #352 (line in Coconut source)
    _coconut_is_data = True  #352 (line in Coconut source)
    __match_args__ = ('exc',)  #352 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #352 (line in Coconut source)
    def __eq__(self, other):  #352 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #352 (line in Coconut source)
    def __hash__(self):  #352 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #352 (line in Coconut source)
    if not TYPE_CHECKING:  #352 (line in Coconut source)
        exc: BaseException  #352 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #352 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #352 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #352 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #352 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #352 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #352 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exc,) = _coconut.data_field_getters(1)  #352 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #352 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exc',))  #352 (line in Coconut source)
if TYPE_CHECKING:  #353 (line in Coconut source)
    class _coconut_data_tuple_Blocked(_coconut.typing.Tuple['IVar[T.Any]', 'GenHaxl[T.Any, T.Any, _coconut_typevar_A_9]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #353 (line in Coconut source)
        pass  #353 (line in Coconut source)
    class _coconut_data_fields_Blocked(_coconut_type_first_Result, _coconut_data_tuple_Blocked[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #353 (line in Coconut source)
        __match_args__ = ('ivar', 'cont')  #353 (line in Coconut source)
        def __new__(cls, ivar: 'IVar[T.Any]', cont: 'GenHaxl[T.Any, T.Any, _coconut_typevar_A_9]'):  #353 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #353 (line in Coconut source)
        @_coconut.property  #353 (line in Coconut source)
        def ivar(self) -> 'IVar[T.Any]':  #353 (line in Coconut source)
            raise _coconut.NotImplementedError()  #353 (line in Coconut source)
        @_coconut.property  #353 (line in Coconut source)
        def cont(self) -> 'GenHaxl[T.Any, T.Any, _coconut_typevar_A_9]':  #353 (line in Coconut source)
            raise _coconut.NotImplementedError()  #353 (line in Coconut source)
else:  #353 (line in Coconut source)
    class _coconut_data_fields_Blocked(_coconut.NamedTuple("Blocked", [("ivar", 'IVar[T.Any]'), ("cont", 'GenHaxl[T.Any, T.Any, _coconut_typevar_A_9]')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #353 (line in Coconut source)
        __slots__ = ()  #353 (line in Coconut source)
class Blocked(_coconut_union_Result[_coconut_typevar_A_9], _coconut_data_fields_Blocked[_coconut_typevar_A_9], _coconut.union_variant):  #353 (line in Coconut source)
    __slots__ = ()  #353 (line in Coconut source)
    _coconut_is_data = True  #353 (line in Coconut source)
    __match_args__ = ('ivar', 'cont')  #353 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #353 (line in Coconut source)
    def __eq__(self, other):  #353 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #353 (line in Coconut source)
    def __hash__(self):  #353 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #353 (line in Coconut source)
    if not TYPE_CHECKING:  #353 (line in Coconut source)
        ivar: IVar[T.Any]  #353 (line in Coconut source)
        cont: GenHaxl[T.Any, T.Any, _coconut_typevar_A_9]  #353 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #353 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #353 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #353 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #353 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #353 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #353 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ivar, cont,) = _coconut.data_field_getters(2)  #353 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #353 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ivar', 'cont'))  #353 (line in Coconut source)
if TYPE_CHECKING:  #354 (line in Coconut source)
    class _coconut_data_tuple_Enter(_coconut.typing.Tuple['Env', 'T.Any', '_coconut.typing.Callable[[Result[T.Any]], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #354 (line in Coconut source)
        pass  #354 (line in Coconut source)
    class _coconut_data_fields_Enter(_coconut_type_first_Result, _coconut_data_tuple_Enter[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #354 (line in Coconut source)
        __match_args__ = ('env', 'action', 'after')  #354 (line in Coconut source)
        def __new__(cls, env: 'Env', action: 'T.Any', after: '_coconut.typing.Callable[[Result[T.Any]], T.Any]') -> 'Enter[_coconut.typing.Any]':  #354 (line in Coconut source)
            raise _coconut.NotImplementedError()  #354 (line in Coconut source)
        @_coconut.property  #354 (line in Coconut source)
        def env(self) -> 'Env':  #354 (line in Coconut source)
            raise _coconut.NotImplementedError()  #354 (line in Coconut source)
        @_coconut.property  #354 (line in Coconut source)
        def action(self) -> 'T.Any':  #354 (line in Coconut source)
            raise _coconut.NotImplementedError()  #354 (line in Coconut source)
        @_coconut.property  #354 (line in Coconut source)
        def after(self) -> '_coconut.typing.Callable[[Result[T.Any]], T.Any]':  #354 (line in Coconut source)
            raise _coconut.NotImplementedError()  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    class _coconut_data_fields_Enter(_coconut.NamedTuple("Enter", [("env", 'Env'), ("action", 'T.Any'), ("after", '_coconut.typing.Callable[[Result[T.Any]], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #354 (line in Coconut source)
        __slots__ = ()  #354 (line in Coconut source)
class Enter(_coconut_union_Result[_coconut_typevar_A_9], _coconut_data_fields_Enter[_coconut_typevar_A_9], _coconut.union_variant):  #354 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ('env', 'action', 'after')  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        env: Env  #354 (line in Coconut source)
        action: T.Any  #354 (line in Coconut source)
        after: _coconut.typing.Callable[[Result[T.Any]], T.Any]  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #354 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env, action, after,) = _coconut.data_field_getters(3)  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env', 'action', 'after'))  #354 (line in Coconut source)


if TYPE_CHECKING:  #341 (line in Coconut source)
    _coconut_never_type_Result: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Done[_coconut.typing.Any], _coconut_data_tuple_Throw[_coconut.typing.Any], _coconut_data_tuple_Raised[_coconut.typing.Any], _coconut_data_tuple_Blocked[_coconut.typing.Any], _coconut_data_tuple_Enter[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #341 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Result, Done[_coconut_typevar_A_9], Throw[_coconut_typevar_A_9], Raised[_coconut_typevar_A_9], Blocked[_coconut_typevar_A_9], Enter[_coconut_typevar_A_9]]  #341 (line in Coconut source)
else:  #341 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Done, Throw, Raised, Blocked, Enter)  #341 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #341 (line in Coconut source)
    Result = _coconut_union_Result  #341 (line in Coconut source)

_coconut_typevar_U_5 = _coconut.typing.TypeVar("_coconut_typevar_U_5", infer_variance=True)  #357 (line in Coconut source)
_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #357 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #357 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #371 (line in Coconut source)
if TYPE_CHECKING:  #357 (line in Coconut source)
    class _coconut_data_fields_GenHaxl(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_U_5, _coconut_typevar_W_2, _coconut_typevar_A_10]):  #357 (line in Coconut source)
        __match_args__ = ('unHaxl',)  #357 (line in Coconut source)
        def __new__(cls, unHaxl: 'T.Any') -> 'GenHaxl[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #357 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
        @_coconut.property  #357 (line in Coconut source)
        def unHaxl(self) -> 'T.Any':  #357 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    class _coconut_data_fields_GenHaxl(_coconut.NamedTuple("GenHaxl", [("unHaxl", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_U_5, _coconut_typevar_W_2, _coconut_typevar_A_10]):  #357 (line in Coconut source)
        __slots__ = ()  #357 (line in Coconut source)
class GenHaxl(_coconut_data_fields_GenHaxl[_coconut_typevar_U_5, _coconut_typevar_W_2, _coconut_typevar_A_10], Computation[_coconut_typevar_A_10], _coconut.typing.Generic[_coconut_typevar_U_5, _coconut_typevar_W_2, _coconut_typevar_A_10]):  #357 (line in Coconut source)
    """
    newtype GenHaxl u w a = GenHaxl {unHaxl :: Env u w -> IO (Result u w a)}
    -- a computation that fetches things, where u is the type of its userEnv, and w
    --  that of what it writes. What it's made from here is either one of the
    --  nodes below, or a function from an Env to a Result, or to another GenHaxl
    """  #363 (line in Coconut source)
    __slots__ = ()  #357 (line in Coconut source)
    _coconut_is_data = True  #357 (line in Coconut source)
    __match_args__ = ('unHaxl',)  #357 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #357 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #357 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #357 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #357 (line in Coconut source)
    def __eq__(self, other):  #357 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #357 (line in Coconut source)
    def __hash__(self):  #357 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        unHaxl: T.Any  #357 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #357 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #357 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #357 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #357 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #357 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unHaxl,) = _coconut.data_field_getters(1)  #357 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #357 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #357 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #357 (line in Coconut source)
        __iter_getitem__ = None  #357 (line in Coconut source)

    @staticmethod  #364 (line in Coconut source)
    def __pure__(x: T.Any) -> GenHaxl:  #365 (line in Coconut source)
        return GenHaxl(Pure(x))  #365 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_0]) -> GenHaxl[_coconut_typevar_U_5, _coconut_typevar_W_2, _coconut_typevar_B_0]:  #367 (line in Coconut source)
        return GenHaxl(_Map(func, self))  #367 (line in Coconut source)


    def __ap__(self, xs: T.Any) -> GenHaxl:  #369 (line in Coconut source)
        return GenHaxl(_Ap(self, asHaxl(xs)))  #369 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_10], GenHaxl[_coconut_typevar_U_5, _coconut_typevar_W_2, _coconut_typevar_B_1]]) -> GenHaxl[_coconut_typevar_U_5, _coconut_typevar_W_2, _coconut_typevar_B_1]:  #371 (line in Coconut source)
        return GenHaxl(  #371 (line in Coconut source)
            Bind(self, func))  #372 (line in Coconut source)


    @staticmethod  #375 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    def __fail__(msg: str) -> GenHaxl:  #376 (line in Coconut source)
        return _coconut_tail_call_of(GenHaxl.__throwM__)(MonadFail(msg))  #376 (line in Coconut source)


    @staticmethod  #378 (line in Coconut source)
    def __mempty__() -> GenHaxl:  #379 (line in Coconut source)
        return GenHaxl(Pure(mempty))  #379 (line in Coconut source)


    @_coconut_tco  #381 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> GenHaxl:  #381 (line in Coconut source)
        return _coconut_tail_call_of(both)(mappend, self, other)  #381 (line in Coconut source)


    @staticmethod  #383 (line in Coconut source)
    def __throwM__(exc: BaseException) -> GenHaxl:  #384 (line in Coconut source)
        return GenHaxl(lambda e: raising(e, exc))  #384 (line in Coconut source)


    def __catch__(self, handler: _coconut.typing.Callable[[BaseException], T.Any]) -> GenHaxl:  #386 (line in Coconut source)
        return GenHaxl(  #386 (line in Coconut source)
            lambda e: Enter(e, self, _coconut_partial(_handling, handler)))  #387 (line in Coconut source)


    def __repr__(self) -> str:  #390 (line in Coconut source)
        return "<GenHaxl>"  #390 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unHaxl',))  #390 (line in Coconut source)

class _Map(_coconut.NamedTuple("_Map", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("action", 'GenHaxl')])):  #393 (line in Coconut source)
    """fmap(func, action)"""  #394 (line in Coconut source)


    __slots__ = ()  #393 (line in Coconut source)
    _coconut_is_data = True  #393 (line in Coconut source)
    __match_args__ = ('func', 'action')  #393 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #393 (line in Coconut source)
    def __eq__(self, other):  #393 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #393 (line in Coconut source)
    def __hash__(self):  #393 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #393 (line in Coconut source)
    if not TYPE_CHECKING:  #393 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #393 (line in Coconut source)
        action: GenHaxl  #393 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #393 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #393 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #393 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #393 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #393 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, action,) = _coconut.data_field_getters(2)  #393 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #393 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'action'))  #393 (line in Coconut source)

class _Ap(_coconut.NamedTuple("_Ap", [("func", 'GenHaxl'), ("action", 'GenHaxl')])):  #397 (line in Coconut source)
    """func `ap` action"""  #398 (line in Coconut source)


    __slots__ = ()  #397 (line in Coconut source)
    _coconut_is_data = True  #397 (line in Coconut source)
    __match_args__ = ('func', 'action')  #397 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #397 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #397 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #397 (line in Coconut source)
    def __eq__(self, other):  #397 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #397 (line in Coconut source)
    def __hash__(self):  #397 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #397 (line in Coconut source)
    if not TYPE_CHECKING:  #397 (line in Coconut source)
        func: GenHaxl  #397 (line in Coconut source)
        action: GenHaxl  #397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #397 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #397 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, action,) = _coconut.data_field_getters(2)  #397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #397 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'action'))  #397 (line in Coconut source)

class _GetIVar(_coconut.NamedTuple("_GetIVar", [("ivar", 'IVar[T.Any]')])):  #401 (line in Coconut source)
    """The computation that waits for an IVar."""  #402 (line in Coconut source)


    __slots__ = ()  #401 (line in Coconut source)
    _coconut_is_data = True  #401 (line in Coconut source)
    __match_args__ = ('ivar',)  #401 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #401 (line in Coconut source)
    def __eq__(self, other):  #401 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #401 (line in Coconut source)
    def __hash__(self):  #401 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #401 (line in Coconut source)
    if not TYPE_CHECKING:  #401 (line in Coconut source)
        ivar: IVar[T.Any]  #401 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #401 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #401 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #401 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #401 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #401 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ivar,) = _coconut.data_field_getters(1)  #401 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #401 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ivar',))  #401 (line in Coconut source)

nullHaxl: GenHaxl = GenHaxl(Pure(None))  #405 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #405 (line in Coconut source)


if TYPE_CHECKING:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def asHaxl(m: T.Any) -> GenHaxl:  #408 (line in Coconut source)
        """A computation, resolving placeholders such as pure(x), and fetching requests."""  #408 (line in Coconut source)

        if _coconut.isinstance(m, GenHaxl):  #411 (line in Coconut source)
            _coconut_case_m_0 = m  #411 (line in Coconut source)
            return _coconut_case_m_0  #411 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(DataSource, _coconut.typing.cast(DataSource, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #412 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #412 (line in Coconut source)
            _coconut_case_m_1 = m  #412 (line in Coconut source)
            return _coconut_case_m_1.__action__()  #412 (line in Coconut source)
        return (asActionOf)(m, nullHaxl)  #413 (line in Coconut source)


else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'GenHaxl'})  #408 (line in Coconut source)
    def asHaxl(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
        """A computation, resolving placeholders such as pure(x), and fetching requests."""  #408 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #408 (line in Coconut source)
        if not _coconut_match_check_3:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #411 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, GenHaxl):  #411 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #411 (line in Coconut source)
                    if not _coconut_match_kwargs:  #411 (line in Coconut source)
                        _coconut_match_check_3 = True  #411 (line in Coconut source)
            if _coconut_match_check_3:  #411 (line in Coconut source)
                m = _coconut_match_set_name_m  #411 (line in Coconut source)

                return m  #411 (line in Coconut source)

        if not _coconut_match_check_3:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #412 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, DataSource):  #412 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #412 (line in Coconut source)
                    if not _coconut_match_kwargs:  #412 (line in Coconut source)
                        _coconut_match_check_3 = True  #412 (line in Coconut source)
            if _coconut_match_check_3:  #412 (line in Coconut source)
                m = _coconut_match_set_name_m  #412 (line in Coconut source)

                return _coconut_tail_call_of(m.__action__)()  #412 (line in Coconut source)

        if not _coconut_match_check_3:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #413 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #413 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_3 = True  #413 (line in Coconut source)
            if _coconut_match_check_3:  #413 (line in Coconut source)
                m = _coconut_match_set_name_m  #413 (line in Coconut source)

                return _coconut_tail_call_of((asActionOf))(m, nullHaxl)  #413 (line in Coconut source)



        if _coconut_match_check_3 is False:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asHaxl', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)




@_coconut_tco  #416 (line in Coconut source)
def both(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> GenHaxl:  #416 (line in Coconut source)
    """
    A function of the results of two computations, whose requests are made
    together. (One of them can be a plain value: x + 1.)
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(func, _operand(xs), _operand(ys))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(both)  #416 (line in Coconut source)


if TYPE_CHECKING:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    def _operand(x: T.Any) -> GenHaxl:  #424 (line in Coconut source)

        _coconut_case_item_0 = x  #426 (line in Coconut source)
        if _coconut.bool():  #426 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #426 (line in Coconut source)
            return asHaxl(_coconut_case_x_0)  #426 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #427 (line in Coconut source)
        return GenHaxl(Pure(_coconut_case_x_1))  #427 (line in Coconut source)


else:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'GenHaxl'})  #424 (line in Coconut source)
    def _operand(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #424 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #424 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #424 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #424 (line in Coconut source)
        if not _coconut_match_check_4:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #426 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, (Monadic, Polymorphic)):  #426 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #426 (line in Coconut source)
                    if not _coconut_match_kwargs:  #426 (line in Coconut source)
                        _coconut_match_check_4 = True  #426 (line in Coconut source)
            if _coconut_match_check_4:  #426 (line in Coconut source)
                x = _coconut_match_set_name_x  #426 (line in Coconut source)

                return _coconut_tail_call_of(asHaxl)(x)  #426 (line in Coconut source)

        if not _coconut_match_check_4:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #427 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_15  #427 (line in Coconut source)
                if not _coconut_match_kwargs:  #427 (line in Coconut source)
                    _coconut_match_check_4 = True  #427 (line in Coconut source)
            if _coconut_match_check_4:  #427 (line in Coconut source)
                x = _coconut_match_set_name_x  #427 (line in Coconut source)

                return GenHaxl(Pure(x))  #427 (line in Coconut source)



        if _coconut_match_check_4 is False:  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operand', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)




def getIVar(ivar: IVar[T.Any]) -> GenHaxl:  #430 (line in Coconut source)
    """
    getIVar :: IVar u w a -> GenHaxl u w a
    """  #433 (line in Coconut source)
    return GenHaxl(_GetIVar(ivar))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getIVar)  #430 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def _ivarResult(e: Env, ivar: IVar[T.Any]) -> Result:  #437 (line in Coconut source)
    _coconut_case_match_to_1 = ivar.contents  #438 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #439 (line in Coconut source)
    if TYPE_CHECKING:  #439 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #439 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #439 (line in Coconut source)
        result = _coconut.unmatched  #439 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, IVarFull):  #439 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is IVarFull and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, IVarFull, 'IVarFull', 1)  #439 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #439 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_16[0]  #439 (line in Coconut source)
            _coconut_case_match_check_1 = True  #439 (line in Coconut source)
    if _coconut_case_match_check_1:  #439 (line in Coconut source)
        result = _coconut_match_set_name_result  #439 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #439 (line in Coconut source)
        return _coconut_tail_call_of(done)(e, result)  #440 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #441 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, IVarEmpty):  #441 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is IVarEmpty and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, IVarEmpty, 'IVarEmpty', 1)  #441 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #441 (line in Coconut source)
                _coconut_case_match_check_1 = True  #441 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #441 (line in Coconut source)
            return Blocked(ivar, getIVar(ivar))  #442 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #438 (line in Coconut source)
        if TYPE_CHECKING:  #438 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #438 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, IVarFull) or _coconut.isinstance(_coconut_case_match_to_1, IVarEmpty):  #438 (line in Coconut source)
                _coconut.match_already_handled()  #438 (line in Coconut source)
            else:  #438 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #438 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #438 (line in Coconut source)
            assert not _coconut.isinstance(ivar.contents, (IVarFull, IVarEmpty))  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ivarResult)  #437 (line in Coconut source)


if TYPE_CHECKING:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def done(e: Env, result: ResultVal[T.Any]) -> Result:  #445 (line in Coconut source)
        """
    done :: Env u w -> ResultVal a w -> IO (Result u w a)
    """  #445 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #445 (line in Coconut source)
            if _coconut.isinstance(result, Ok) or _coconut.isinstance(result, ThrowHaxl) or _coconut.isinstance(result, ThrowIO):  #445 (line in Coconut source)
                pass  #445 (line in Coconut source)
            else:  #445 (line in Coconut source)
                _coconut.match_must_be_total(result)  #445 (line in Coconut source)
        if _coconut.isinstance(result, Ok):  #450 (line in Coconut source)
            x = result.x  #450 (line in Coconut source)
            return Done(x)  #450 (line in Coconut source)
        if _coconut.isinstance(result, ThrowHaxl):  #451 (line in Coconut source)
            _coconut_case_exc_0 = result.exc  #451 (line in Coconut source)
            return raising(e, _coconut_case_exc_0)  #451 (line in Coconut source)
        if _coconut.isinstance(result, ThrowIO):  #452 (line in Coconut source)
            _coconut_case_exc_1 = result.exc  #452 (line in Coconut source)
            return Raised(_coconut_case_exc_1)  #452 (line in Coconut source)


        raise _coconut.NotImplementedError  #445 (line in Coconut source)
else:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    @_coconut_match_params('2 e, result', {"e": 'Env', "result": 'ResultVal[T.Any]', "return": 'Result'})  #445 (line in Coconut source)
    def done(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
        """
    done :: Env u w -> ResultVal a w -> IO (Result u w a)
    """  #445 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #445 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
        if not _coconut_match_check_5:  #450 (line in Coconut source)
            if _coconut_match_args_len == 2:  #450 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #450 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Ok):  #450 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Ok and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, Ok, 'Ok', 2)  #450 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #450 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #450 (line in Coconut source)
                        if not _coconut_match_kwargs:  #450 (line in Coconut source)
                            _coconut_match_check_5 = True  #450 (line in Coconut source)
            if _coconut_match_check_5:  #450 (line in Coconut source)
                x = _coconut_match_set_name_x  #450 (line in Coconut source)

                return Done(x)  #450 (line in Coconut source)

        if not _coconut_match_check_5:  #451 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #451 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #451 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #451 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ThrowHaxl):  #451 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ThrowHaxl and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, ThrowHaxl, 'ThrowHaxl', 2)  #451 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #451 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_21[0]  #451 (line in Coconut source)
                        if not _coconut_match_kwargs:  #451 (line in Coconut source)
                            _coconut_match_check_5 = True  #451 (line in Coconut source)
            if _coconut_match_check_5:  #451 (line in Coconut source)
                e = _coconut_match_set_name_e  #451 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #451 (line in Coconut source)

                return _coconut_tail_call_of(raising)(e, exc)  #451 (line in Coconut source)

        if not _coconut_match_check_5:  #452 (line in Coconut source)
            if _coconut_match_args_len == 2:  #452 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #452 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ThrowIO):  #452 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ThrowIO and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, ThrowIO, 'ThrowIO', 1)  #452 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #452 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_23[0]  #452 (line in Coconut source)
                        if not _coconut_match_kwargs:  #452 (line in Coconut source)
                            _coconut_match_check_5 = True  #452 (line in Coconut source)
            if _coconut_match_check_5:  #452 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #452 (line in Coconut source)

                return Raised(exc)  #452 (line in Coconut source)



        if _coconut_match_check_5 is False:  #445 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def done', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)




def getIVarWithWrites(ivar: IVar[T.Any]) -> GenHaxl:  #455 (line in Coconut source)
    """
    getIVarWithWrites :: Monoid w => IVar u w a -> GenHaxl u w a
    -- the result, writing everything that was written while computing it
    """  #459 (line in Coconut source)
    return GenHaxl(lambda e: _ivarWithWrites(e, ivar))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getIVarWithWrites)  #455 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def _ivarWithWrites(e: Env, ivar: IVar[T.Any]) -> Result:  #463 (line in Coconut source)
    _coconut_case_match_to_2 = ivar.contents  #464 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #465 (line in Coconut source)
    if TYPE_CHECKING:  #465 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #465 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #465 (line in Coconut source)
        result = _coconut.unmatched  #465 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, IVarFull):  #465 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is IVarFull and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, IVarFull, 'IVarFull', 1)  #465 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #465 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_24[0]  #465 (line in Coconut source)
            _coconut_case_match_check_2 = True  #465 (line in Coconut source)
    if _coconut_case_match_check_2:  #465 (line in Coconut source)
        result = _coconut_match_set_name_result  #465 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #465 (line in Coconut source)
        logWrites(e, writesOf(result))  #466 (line in Coconut source)
        return _coconut_tail_call_of(done)(e, result)  #467 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #468 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #468 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, IVarEmpty):  #468 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is IVarEmpty and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, IVarEmpty, 'IVarEmpty', 1)  #468 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #468 (line in Coconut source)
                _coconut_case_match_check_2 = True  #468 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #468 (line in Coconut source)
            return Blocked(ivar, getIVarWithWrites(ivar))  #469 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #464 (line in Coconut source)
        if TYPE_CHECKING:  #464 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #464 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, IVarFull) or _coconut.isinstance(_coconut_case_match_to_2, IVarEmpty):  #464 (line in Coconut source)
                _coconut.match_already_handled()  #464 (line in Coconut source)
            else:  #464 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #464 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #464 (line in Coconut source)
            assert not _coconut.isinstance(ivar.contents, (IVarFull, IVarEmpty))  #464 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ivarWithWrites)  #463 (line in Coconut source)


if TYPE_CHECKING:  #472 (line in Coconut source)
    def writesOf(result: ResultVal[T.Any]) -> T.Any:  #472 (line in Coconut source)
        """What was written on the way to a result."""  #472 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #476 (line in Coconut source)
        if _coconut.isinstance(result, Ok) and _coconut.isinstance(result.writes, Just) and _coconut.bool():  #475 (line in Coconut source)
            _coconut_case_writes_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result.writes))[0]  #475 (line in Coconut source)
            return _coconut_case_writes_0  #475 (line in Coconut source)
        if _coconut.isinstance(result, ThrowHaxl) and _coconut.isinstance(result.writes, Just) and _coconut.bool():  #476 (line in Coconut source)
            _coconut_case_writes_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result.writes))[0]  #476 (line in Coconut source)
            return _coconut_case_writes_1  #476 (line in Coconut source)
        return mempty  #477 (line in Coconut source)


else:  #472 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'ResultVal[T.Any]', "return": 'T.Any'})  #472 (line in Coconut source)
    def writesOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)
        """What was written on the way to a result."""  #472 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #472 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
        if not TYPE_CHECKING:  #472 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_sentinel  #472 (line in Coconut source)
        if not _coconut_match_check_6:  #475 (line in Coconut source)
            if _coconut_match_args_len == 1:  #475 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Ok):  #475 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Ok and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, Ok, 'Ok', 2)  #475 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #475 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[1]  #475 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #475 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #475 (line in Coconut source)
                                _coconut_match_set_name_writes = _coconut_match_temp_26[0]  #475 (line in Coconut source)
                                if not _coconut_match_kwargs:  #475 (line in Coconut source)
                                    _coconut_match_check_6 = True  #475 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #475 (line in Coconut source)
                                _coconut_match_check_6 = None  #475 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #475 (line in Coconut source)
            if _coconut_match_check_6:  #475 (line in Coconut source)
                writes = _coconut_match_set_name_writes  #475 (line in Coconut source)

                return writes  #475 (line in Coconut source)

        if not _coconut_match_check_6:  #476 (line in Coconut source)
            if _coconut_match_args_len == 1:  #476 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, ThrowHaxl):  #476 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is ThrowHaxl and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, ThrowHaxl, 'ThrowHaxl', 2)  #476 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #476 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[1]  #476 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_match_temp_32 or _coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #476 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_26 is not _coconut_match_temp_32 else _coconut_match_temp_32  # type: _coconut_matched_fields  #476 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #476 (line in Coconut source)
                                _coconut_match_set_name_writes = _coconut_match_temp_33[0]  #476 (line in Coconut source)
                                if not _coconut_match_kwargs:  #476 (line in Coconut source)
                                    _coconut_match_check_6 = True  #476 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #476 (line in Coconut source)
                                _coconut_match_check_6 = None  #476 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_32, Just, 'Just', 1, ())  #476 (line in Coconut source)
            if _coconut_match_check_6:  #476 (line in Coconut source)
                writes = _coconut_match_set_name_writes  #476 (line in Coconut source)

                return writes  #476 (line in Coconut source)

        if not _coconut_match_check_6:  #477 (line in Coconut source)
            if _coconut_match_args_len == 1:  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_6 = True  #477 (line in Coconut source)
            if _coconut_match_check_6:  #477 (line in Coconut source)

                return mempty  #477 (line in Coconut source)



        if not _coconut_match_check_6:  #472 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def writesOf', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_2)  #472 (line in Coconut source)




@_coconut_tco  #480 (line in Coconut source)
def logWrites(e: Env, writes: T.Any) -> Unit:  #480 (line in Coconut source)
    if (isinstance)(writes, Mempty):  #481 (line in Coconut source)
        return ()  #481 (line in Coconut source)
    return _coconut_tail_call_of(modifyRef)(e.writeLogsRef, (_coconut_complex_partial(mappend, {1: writes}, 2, ())))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWrites)  #480 (line in Coconut source)


def raising(e: Env, exc: BaseException) -> Result:  #484 (line in Coconut source)
    """
    raise :: Exception e => Env u w -> e -> IO (Result u w a)
    """  #487 (line in Coconut source)
    return Throw(  #488 (line in Coconut source)
        exc.withLabels([*reversed(e.profCurrent.profLabelStack),]) if  #489 (line in Coconut source)
        (isinstance)(exc, HaxlException)  #490 (line in Coconut source)
        and testReportFlag(ReportExceptionLabelStack(), e.flags.report)  #491 (line in Coconut source)
        else exc)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raising)  #484 (line in Coconut source)


if TYPE_CHECKING:  #496 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    def _handling(handler: _coconut.typing.Callable[[BaseException], T.Any], result: Result) -> T.Any:  #496 (line in Coconut source)

        if _coconut.isinstance(result, Throw):  #498 (line in Coconut source)
            exc = result.exc  #498 (line in Coconut source)
            return handler(exc)  #498 (line in Coconut source)
        if _coconut.isinstance(result, Blocked):  #499 (line in Coconut source)
            ivar = result.ivar  #499 (line in Coconut source)
            cont = result.cont  #499 (line in Coconut source)
            return Blocked(ivar, cont.__catch__(handler))  #499 (line in Coconut source)
        return result  #500 (line in Coconut source)


# Running a computation as far as it gets, with a stack of what to do with each
#  result: a function to bind to, or one of these:


else:  #496 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    @_coconut_match_params('0 handler, result', {"handler": '_coconut.typing.Callable[[BaseException], T.Any]', "result": 'Result', "return": 'T.Any'})  #496 (line in Coconut source)
    def _handling(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #496 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #496 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #496 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #496 (line in Coconut source)
        if not _coconut_match_check_7:  #498 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handler" not in _coconut_match_kwargs):  #498 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_args[0]  #498 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Throw):  #498 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is Throw and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, Throw, 'Throw', 1)  #498 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #498 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_35[0]  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_7 = True  #498 (line in Coconut source)
            if _coconut_match_check_7:  #498 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #498 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #498 (line in Coconut source)

                return _coconut_tail_call_of(handler)(exc)  #498 (line in Coconut source)

        if not _coconut_match_check_7:  #499 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handler" not in _coconut_match_kwargs):  #499 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_args[0]  #499 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Blocked):  #499 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Blocked and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, Blocked, 'Blocked', 2)  #499 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #499 (line in Coconut source)
                        _coconut_match_set_name_ivar = _coconut_match_temp_37[0]  #499 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_37[1]  #499 (line in Coconut source)
                        if not _coconut_match_kwargs:  #499 (line in Coconut source)
                            _coconut_match_check_7 = True  #499 (line in Coconut source)
            if _coconut_match_check_7:  #499 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #499 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #499 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #499 (line in Coconut source)

                return Blocked(ivar, cont.__catch__(handler))  #499 (line in Coconut source)

        if not _coconut_match_check_7:  #500 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #500 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #500 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_38  #500 (line in Coconut source)
                if not _coconut_match_kwargs:  #500 (line in Coconut source)
                    _coconut_match_check_7 = True  #500 (line in Coconut source)
            if _coconut_match_check_7:  #500 (line in Coconut source)
                result = _coconut_match_set_name_result  #500 (line in Coconut source)

                return result  #500 (line in Coconut source)







        if _coconut_match_check_7 is False:  #496 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handling', _coconut_match_args, _coconut_match_kwargs)  #496 (line in Coconut source)




class _Mapping(_coconut.NamedTuple("_Mapping", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #507 (line in Coconut source)
    """fmap(func, _)"""  #508 (line in Coconut source)


    __slots__ = ()  #507 (line in Coconut source)
    _coconut_is_data = True  #507 (line in Coconut source)
    __match_args__ = ('func',)  #507 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #507 (line in Coconut source)
    def __eq__(self, other):  #507 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #507 (line in Coconut source)
    def __hash__(self):  #507 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #507 (line in Coconut source)
    if not TYPE_CHECKING:  #507 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #507 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #507 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #507 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #507 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #507 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #507 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #507 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #507 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #507 (line in Coconut source)

class _Argument(_coconut.NamedTuple("_Argument", [("action", 'GenHaxl')])):  #511 (line in Coconut source)
    """_ `ap` action"""  #512 (line in Coconut source)


    __slots__ = ()  #511 (line in Coconut source)
    _coconut_is_data = True  #511 (line in Coconut source)
    __match_args__ = ('action',)  #511 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #511 (line in Coconut source)
    def __eq__(self, other):  #511 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #511 (line in Coconut source)
    def __hash__(self):  #511 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #511 (line in Coconut source)
    if not TYPE_CHECKING:  #511 (line in Coconut source)
        action: GenHaxl  #511 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #511 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #511 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #511 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #511 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #511 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #511 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #511 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #511 (line in Coconut source)

class _BlockedFunction(_coconut.NamedTuple("_BlockedFunction", [("ivar", 'IVar[T.Any]'), ("cont", 'GenHaxl')])):  #515 (line in Coconut source)
    """cont `ap` _, where cont is waiting for ivar"""  #516 (line in Coconut source)


    __slots__ = ()  #515 (line in Coconut source)
    _coconut_is_data = True  #515 (line in Coconut source)
    __match_args__ = ('ivar', 'cont')  #515 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #515 (line in Coconut source)
    def __eq__(self, other):  #515 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #515 (line in Coconut source)
    def __hash__(self):  #515 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #515 (line in Coconut source)
    if not TYPE_CHECKING:  #515 (line in Coconut source)
        ivar: IVar[T.Any]  #515 (line in Coconut source)
        cont: GenHaxl  #515 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #515 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #515 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #515 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #515 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #515 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ivar, cont,) = _coconut.data_field_getters(2)  #515 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #515 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ivar', 'cont'))  #515 (line in Coconut source)

class _Leave(_coconut.NamedTuple("_Leave", [("env", 'Env'), ("after", '_coconut.typing.Callable[[Result], T.Any]')])):  #519 (line in Coconut source)
    """The end of an Enter, and the environment that it was in."""  #520 (line in Coconut source)


    __slots__ = ()  #519 (line in Coconut source)
    _coconut_is_data = True  #519 (line in Coconut source)
    __match_args__ = ('env', 'after')  #519 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #519 (line in Coconut source)
    def __eq__(self, other):  #519 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #519 (line in Coconut source)
    def __hash__(self):  #519 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #519 (line in Coconut source)
    if not TYPE_CHECKING:  #519 (line in Coconut source)
        env: Env  #519 (line in Coconut source)
        after: _coconut.typing.Callable[[Result], T.Any]  #519 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #519 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #519 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #519 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #519 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #519 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env, after,) = _coconut.data_field_getters(2)  #519 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #519 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env', 'after'))  #519 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def _asStep(m: T.Any) -> T.Any:  #523 (line in Coconut source)
    if (_coconut.isinstance)(m, (Done, Throw, Raised, Blocked, Enter)):  #524 (line in Coconut source)
        return m  #524 (line in Coconut source)
    return _coconut_tail_call_of(asHaxl)(m)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asStep)  #523 (line in Coconut source)


def _calling(func: T.Any, x: T.Any) -> T.Any:  #528 (line in Coconut source)
    """What a computation goes on with, or the exception that finding out raised."""  #529 (line in Coconut source)
    try:  #530 (line in Coconut source)
        return _asStep(func(x))  #531 (line in Coconut source)
    except Exception as exc:  #532 (line in Coconut source)
        return Raised(exc)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calling)  #528 (line in Coconut source)


def _mapping(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> Result:  #536 (line in Coconut source)
    try:  #537 (line in Coconut source)
        return Done(func(x))  #538 (line in Coconut source)
    except Exception as exc:  #539 (line in Coconut source)
        return Raised(exc)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping)  #536 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def runStep(e: Env, m: T.Any) -> Result[T.Any]:  #543 (line in Coconut source)
    """
    What a computation results in, as far as it can go now.
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(_run)(e, _asStep(m), ())  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStep)  #543 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def _run(e: Env, m: T.Any, frames: _Frames) -> Result[T.Any]:  #550 (line in Coconut source)
    while True:  #550 (line in Coconut source)
        if (_coconut.isinstance)(m, GenHaxl):  #551 (line in Coconut source)
            _coconut_case_match_to_3 = m.unHaxl  #552 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #553 (line in Coconut source)
            if TYPE_CHECKING:  #553 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #553 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #553 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut.unmatched  #553 (line in Coconut source)
                first = _coconut.unmatched  #553 (line in Coconut source)
                cont = _coconut.unmatched  #553 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #553 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_3, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #553 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #553 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_39[0]  #553 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_39[1]  #553 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #553 (line in Coconut source)
            if _coconut_case_match_check_3:  #553 (line in Coconut source)
                first = _coconut_match_set_name_first  #553 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #553 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #553 (line in Coconut source)
                try:  #554 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #554 (line in Coconut source)
                except _coconut.NameError:  #554 (line in Coconut source)
                    _coconut_tre_check_0 = False  #554 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #554 (line in Coconut source)
                    (e, m, frames,) = (e, first, (cont, frames),)  #554 (line in Coconut source)
                    continue  #554 (line in Coconut source)
                else:  #554 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(e, first, (cont, frames))  #554 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #555 (line in Coconut source)
                if TYPE_CHECKING:  #555 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #555 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #555 (line in Coconut source)
                    x = _coconut.unmatched  #555 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #555 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_3, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #555 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #555 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40[0]  #555 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #555 (line in Coconut source)
                if _coconut_case_match_check_3:  #555 (line in Coconut source)
                    x = _coconut_match_set_name_x  #555 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #555 (line in Coconut source)
                    try:  #556 (line in Coconut source)
                        _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #556 (line in Coconut source)
                    except _coconut.NameError:  #556 (line in Coconut source)
                        _coconut_tre_check_0 = False  #556 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #556 (line in Coconut source)
                        (e, m, frames,) = (e, Done(x), frames,)  #556 (line in Coconut source)
                        continue  #556 (line in Coconut source)
                    else:  #556 (line in Coconut source)
                        return _coconut_tail_call_of(_run)(e, Done(x), frames)  #556 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #557 (line in Coconut source)
                if TYPE_CHECKING:  #557 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #557 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut.unmatched  #557 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut.unmatched  #557 (line in Coconut source)
                    func = _coconut.unmatched  #557 (line in Coconut source)
                    action = _coconut.unmatched  #557 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _Map):  #557 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Map and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Map, '_Map', 2)  #557 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #557 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_41[0]  #557 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_41[1]  #557 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #557 (line in Coconut source)
                if _coconut_case_match_check_3:  #557 (line in Coconut source)
                    func = _coconut_match_set_name_func  #557 (line in Coconut source)
                    action = _coconut_match_set_name_action  #557 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #557 (line in Coconut source)
                    try:  #558 (line in Coconut source)
                        _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #558 (line in Coconut source)
                    except _coconut.NameError:  #558 (line in Coconut source)
                        _coconut_tre_check_0 = False  #558 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #558 (line in Coconut source)
                        (e, m, frames,) = (e, action, (_Mapping(func), frames),)  #558 (line in Coconut source)
                        continue  #558 (line in Coconut source)
                    else:  #558 (line in Coconut source)
                        return _coconut_tail_call_of(_run)(e, action, (_Mapping(func), frames))  #558 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #559 (line in Coconut source)
                if TYPE_CHECKING:  #559 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #559 (line in Coconut source)
                    _coconut_match_set_name_function = _coconut.unmatched  #559 (line in Coconut source)
                    _coconut_match_set_name_argument = _coconut.unmatched  #559 (line in Coconut source)
                    function = _coconut.unmatched  #559 (line in Coconut source)
                    argument = _coconut.unmatched  #559 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _Ap):  #559 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Ap and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Ap, '_Ap', 2)  #559 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #559 (line in Coconut source)
                        _coconut_match_set_name_function = _coconut_match_temp_42[0]  #559 (line in Coconut source)
                        _coconut_match_set_name_argument = _coconut_match_temp_42[1]  #559 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #559 (line in Coconut source)
                if _coconut_case_match_check_3:  #559 (line in Coconut source)
                    function = _coconut_match_set_name_function  #559 (line in Coconut source)
                    argument = _coconut_match_set_name_argument  #559 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #559 (line in Coconut source)
                    try:  #560 (line in Coconut source)
                        _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #560 (line in Coconut source)
                    except _coconut.NameError:  #560 (line in Coconut source)
                        _coconut_tre_check_0 = False  #560 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #560 (line in Coconut source)
                        (e, m, frames,) = (e, function, (_Argument(argument), frames),)  #560 (line in Coconut source)
                        continue  #560 (line in Coconut source)
                    else:  #560 (line in Coconut source)
                        return _coconut_tail_call_of(_run)(e, function, (_Argument(argument), frames))  #560 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #561 (line in Coconut source)
                if TYPE_CHECKING:  #561 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #561 (line in Coconut source)
                    _coconut_match_set_name_ivar = _coconut.unmatched  #561 (line in Coconut source)
                    ivar = _coconut.unmatched  #561 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _GetIVar):  #561 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _GetIVar and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _GetIVar, '_GetIVar', 1)  #561 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #561 (line in Coconut source)
                        _coconut_match_set_name_ivar = _coconut_match_temp_43[0]  #561 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #561 (line in Coconut source)
                if _coconut_case_match_check_3:  #561 (line in Coconut source)
                    ivar = _coconut_match_set_name_ivar  #561 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #561 (line in Coconut source)
                    try:  #562 (line in Coconut source)
                        _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #562 (line in Coconut source)
                    except _coconut.NameError:  #562 (line in Coconut source)
                        _coconut_tre_check_0 = False  #562 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #562 (line in Coconut source)
                        (e, m, frames,) = (e, _ivarResult(e, ivar), frames,)  #562 (line in Coconut source)
                        continue  #562 (line in Coconut source)
                    else:  #562 (line in Coconut source)
                        return _coconut_tail_call_of(_run)(e, _ivarResult(e, ivar), frames)  #562 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #563 (line in Coconut source)
                if TYPE_CHECKING:  #563 (line in Coconut source)
                    step = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #563 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_3, (_coconut.unhandled_data_type(Bind, 2)[0] or Bind, _coconut.unhandled_data_type(Pure, 1)[0] or Pure, _Map, _Ap, _GetIVar))  #563 (line in Coconut source)
                step = _coconut_case_match_to_3  #563 (line in Coconut source)
                try:  #564 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #564 (line in Coconut source)
                except _coconut.NameError:  #564 (line in Coconut source)
                    _coconut_tre_check_0 = False  #564 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #564 (line in Coconut source)
                    (e, m, frames,) = (e, _calling(step, e), frames,)  #564 (line in Coconut source)
                    continue  #564 (line in Coconut source)
                else:  #564 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(e, _calling(step, e), frames)  #564 (line in Coconut source)

        if (_coconut.isinstance)(m, Enter):  #565 (line in Coconut source)
            try:  #566 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #566 (line in Coconut source)
            except _coconut.NameError:  #566 (line in Coconut source)
                _coconut_tre_check_0 = False  #566 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #566 (line in Coconut source)
                (e, m, frames,) = (m.env, asHaxl(m.action), (_Leave(e, m.after), frames),)  #566 (line in Coconut source)
                continue  #566 (line in Coconut source)
            else:  #566 (line in Coconut source)
                return _coconut_tail_call_of(_run)(m.env, asHaxl(m.action), (_Leave(e, m.after), frames))  #566 (line in Coconut source)

        if not frames:  #567 (line in Coconut source)
            return m  #568 (line in Coconut source)
        e_, m_, frames_ = _resume(e, m, frames[0], frames[1])  #569 (line in Coconut source)
        try:  #570 (line in Coconut source)
            _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #570 (line in Coconut source)
        except _coconut.NameError:  #570 (line in Coconut source)
            _coconut_tre_check_0 = False  #570 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #570 (line in Coconut source)
            (e, m, frames,) = (e_, m_, frames_,)  #570 (line in Coconut source)
            continue  #570 (line in Coconut source)
        else:  #570 (line in Coconut source)
            return _coconut_tail_call_of(_run)(e_, m_, frames_)  #570 (line in Coconut source)
        return None  #550 (line in Coconut source)


_coconut_recursive_func_0 = _run  #550 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #550 (line in Coconut source)


if TYPE_CHECKING:  #573 (line in Coconut source)
    _Frames = _coconut.TypeAliasType("_Frames", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #573 (line in Coconut source)
else:  #573 (line in Coconut source)
    _Frames = _coconut_type_alias('_Frames', 'T.Tuple[T.Any, ...]', _coconut.globals())  #573 (line in Coconut source)



@_coconut_tco  #576 (line in Coconut source)
def _resume(  #576 (line in Coconut source)
    e: Env,  #577 (line in Coconut source)
    result: Result[T.Any],  #578 (line in Coconut source)
    frame: T.Any,  #579 (line in Coconut source)
    frames: _Frames) -> (  #580 (line in Coconut source)
    _coconut.typing.Tuple[Env, T.Any, _Frames]):  #581 (line in Coconut source)
    """What a frame makes of a result."""  #582 (line in Coconut source)
    _coconut_case_match_to_4 = frame  #583 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #584 (line in Coconut source)
    if TYPE_CHECKING:  #584 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #584 (line in Coconut source)
        _coconut_match_set_name_outer = _coconut.unmatched  #584 (line in Coconut source)
        _coconut_match_set_name_after = _coconut.unmatched  #584 (line in Coconut source)
        outer = _coconut.unmatched  #584 (line in Coconut source)
        after = _coconut.unmatched  #584 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, _Leave):  #584 (line in Coconut source)
        _coconut_match_temp_44 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Leave and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Leave, '_Leave', 2)  #584 (line in Coconut source)
        if _coconut_match_temp_44 is not None:  #584 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_match_temp_44[0]  #584 (line in Coconut source)
            _coconut_match_set_name_after = _coconut_match_temp_44[1]  #584 (line in Coconut source)
            _coconut_case_match_check_4 = True  #584 (line in Coconut source)
    if _coconut_case_match_check_4:  #584 (line in Coconut source)
        outer = _coconut_match_set_name_outer  #584 (line in Coconut source)
        after = _coconut_match_set_name_after  #584 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #584 (line in Coconut source)
        return (outer, _calling(after, result), frames)  #585 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #586 (line in Coconut source)
        if TYPE_CHECKING:  #586 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #586 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #586 (line in Coconut source)
            func = _coconut.unmatched  #586 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Mapping):  #586 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Mapping and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _Mapping, '_Mapping', 1)  #586 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #586 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_45[0]  #586 (line in Coconut source)
                _coconut_case_match_check_4 = True  #586 (line in Coconut source)
        if _coconut_case_match_check_4:  #586 (line in Coconut source)
            func = _coconut_match_set_name_func  #586 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #586 (line in Coconut source)
            return (e, _mapped(func, result), frames)  #587 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #588 (line in Coconut source)
        if TYPE_CHECKING:  #588 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #588 (line in Coconut source)
            _coconut_match_set_name_argument = _coconut.unmatched  #588 (line in Coconut source)
            argument = _coconut.unmatched  #588 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Argument):  #588 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Argument and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _Argument, '_Argument', 1)  #588 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #588 (line in Coconut source)
                _coconut_match_set_name_argument = _coconut_match_temp_46[0]  #588 (line in Coconut source)
                _coconut_case_match_check_4 = True  #588 (line in Coconut source)
        if _coconut_case_match_check_4:  #588 (line in Coconut source)
            argument = _coconut_match_set_name_argument  #588 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #588 (line in Coconut source)
            return _coconut_tail_call_of(_applied)(e, result, argument, frames)  #589 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #590 (line in Coconut source)
        if TYPE_CHECKING:  #590 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #590 (line in Coconut source)
            _coconut_match_set_name_ivar = _coconut.unmatched  #590 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #590 (line in Coconut source)
            ivar = _coconut.unmatched  #590 (line in Coconut source)
            cont = _coconut.unmatched  #590 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _BlockedFunction):  #590 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _BlockedFunction and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _BlockedFunction, '_BlockedFunction', 2)  #590 (line in Coconut source)
            if _coconut_match_temp_47 is not None:  #590 (line in Coconut source)
                _coconut_match_set_name_ivar = _coconut_match_temp_47[0]  #590 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_47[1]  #590 (line in Coconut source)
                _coconut_case_match_check_4 = True  #590 (line in Coconut source)
        if _coconut_case_match_check_4:  #590 (line in Coconut source)
            ivar = _coconut_match_set_name_ivar  #590 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #590 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #590 (line in Coconut source)
            return (e, _appliedLater(e, ivar, cont, result), frames)  #591 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #592 (line in Coconut source)
        if TYPE_CHECKING:  #592 (line in Coconut source)
            assert not _coconut.isinstance(frame, (_Leave, _Mapping, _Argument, _BlockedFunction))  #592 (line in Coconut source)
        return (e, _bound(frame, result), frames)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #576 (line in Coconut source)


if TYPE_CHECKING:  #596 (line in Coconut source)
    @_coconut_tco  #596 (line in Coconut source)
    def _bound(func: _coconut.typing.Callable[[T.Any], T.Any], result: Result) -> T.Any:  #596 (line in Coconut source)

        if _coconut.isinstance(result, Done):  #598 (line in Coconut source)
            x = result.x  #598 (line in Coconut source)
            return _calling(func, x)  #598 (line in Coconut source)
        if _coconut.isinstance(result, Blocked):  #599 (line in Coconut source)
            ivar = result.ivar  #599 (line in Coconut source)
            cont = result.cont  #599 (line in Coconut source)
            return Blocked(ivar, cont.__bind__(func))  #599 (line in Coconut source)
        return result  #600 (line in Coconut source)


else:  #596 (line in Coconut source)
    @_coconut_tco  #596 (line in Coconut source)
    @_coconut_match_params('0 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Result', "return": 'T.Any'})  #596 (line in Coconut source)
    def _bound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #596 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #596 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #596 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #596 (line in Coconut source)
        if not _coconut_match_check_8:  #598 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #598 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #598 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #598 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Done):  #598 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Done and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, Done, 'Done', 1)  #598 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #598 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_49[0]  #598 (line in Coconut source)
                        if not _coconut_match_kwargs:  #598 (line in Coconut source)
                            _coconut_match_check_8 = True  #598 (line in Coconut source)
            if _coconut_match_check_8:  #598 (line in Coconut source)
                func = _coconut_match_set_name_func  #598 (line in Coconut source)
                x = _coconut_match_set_name_x  #598 (line in Coconut source)

                return _coconut_tail_call_of(_calling)(func, x)  #598 (line in Coconut source)

        if not _coconut_match_check_8:  #599 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #599 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #599 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #599 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Blocked):  #599 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Blocked and _coconut.len(_coconut_match_temp_50) == 2 else _coconut_match_data_fields(_coconut_match_temp_50, Blocked, 'Blocked', 2)  #599 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #599 (line in Coconut source)
                        _coconut_match_set_name_ivar = _coconut_match_temp_51[0]  #599 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_51[1]  #599 (line in Coconut source)
                        if not _coconut_match_kwargs:  #599 (line in Coconut source)
                            _coconut_match_check_8 = True  #599 (line in Coconut source)
            if _coconut_match_check_8:  #599 (line in Coconut source)
                func = _coconut_match_set_name_func  #599 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #599 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #599 (line in Coconut source)

                return Blocked(ivar, cont.__bind__(func))  #599 (line in Coconut source)

        if not _coconut_match_check_8:  #600 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #600 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #600 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_52  #600 (line in Coconut source)
                if not _coconut_match_kwargs:  #600 (line in Coconut source)
                    _coconut_match_check_8 = True  #600 (line in Coconut source)
            if _coconut_match_check_8:  #600 (line in Coconut source)
                result = _coconut_match_set_name_result  #600 (line in Coconut source)

                return result  #600 (line in Coconut source)



        if _coconut_match_check_8 is False:  #596 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bound', _coconut_match_args, _coconut_match_kwargs)  #596 (line in Coconut source)




if TYPE_CHECKING:  #603 (line in Coconut source)
    def _applied(e: Env, result: Result, argument: GenHaxl, frames: _Frames) -> (_coconut.typing.Tuple[Env, T.Any, _Frames]):  #603 (line in Coconut source)
        """What to do with an argument, given how far its function got."""  #603 (line in Coconut source)

        if _coconut.isinstance(result, Done):  #611 (line in Coconut source)
            func = result.x  #611 (line in Coconut source)
            return (e, argument, (_Mapping(func), frames))  #611 (line in Coconut source)
        if _coconut.isinstance(result, Blocked):  #612 (line in Coconut source)
            ivar = result.ivar  #612 (line in Coconut source)
            cont = result.cont  #612 (line in Coconut source)
            return (e, argument, (_BlockedFunction(ivar, cont), frames))  #613 (line in Coconut source)
        return (e, result, frames)  #615 (line in Coconut source)


else:  #603 (line in Coconut source)
    @_coconut_match_params('0 e, result, argument, frames', {"e": 'Env', "result": 'Result', "argument": 'GenHaxl', "frames": '_Frames', "return": '(_coconut.typing.Tuple[Env, T.Any, _Frames])'})  #603 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #603 (line in Coconut source)
        """What to do with an argument, given how far its function got."""  #603 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #603 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #603 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #603 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #603 (line in Coconut source)
        if not _coconut_match_check_9:  #611 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #611 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("e" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("argument" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("frames" in _coconut_match_kwargs)):  #611 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #611 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #611 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("argument")  #611 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("frames")  #611 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Done):  #611 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Done and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Done, 'Done', 1)  #611 (line in Coconut source)
                    _coconut_match_set_name_argument = _coconut_match_temp_54  #611 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_temp_55  #611 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #611 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_56[0]  #611 (line in Coconut source)
                        if not _coconut_match_kwargs:  #611 (line in Coconut source)
                            _coconut_match_check_9 = True  #611 (line in Coconut source)
            if _coconut_match_check_9:  #611 (line in Coconut source)
                e = _coconut_match_set_name_e  #611 (line in Coconut source)
                func = _coconut_match_set_name_func  #611 (line in Coconut source)
                argument = _coconut_match_set_name_argument  #611 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #611 (line in Coconut source)

                return (e, argument, (_Mapping(func), frames))  #611 (line in Coconut source)

        if not _coconut_match_check_9:  #612 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #612 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("e" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("argument" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("frames" in _coconut_match_kwargs)):  #612 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #612 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #612 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("argument")  #612 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("frames")  #612 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Blocked):  #612 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Blocked and _coconut.len(_coconut_match_temp_57) == 2 else _coconut_match_data_fields(_coconut_match_temp_57, Blocked, 'Blocked', 2)  #612 (line in Coconut source)
                    _coconut_match_set_name_argument = _coconut_match_temp_58  #612 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_temp_59  #612 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #612 (line in Coconut source)
                        _coconut_match_set_name_ivar = _coconut_match_temp_60[0]  #612 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_60[1]  #612 (line in Coconut source)
                        if not _coconut_match_kwargs:  #612 (line in Coconut source)
                            _coconut_match_check_9 = True  #612 (line in Coconut source)
            if _coconut_match_check_9:  #612 (line in Coconut source)
                e = _coconut_match_set_name_e  #612 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #612 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #612 (line in Coconut source)
                argument = _coconut_match_set_name_argument  #612 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #612 (line in Coconut source)

                return (e, argument, (_BlockedFunction(ivar, cont), frames))  #613 (line in Coconut source)

        if not _coconut_match_check_9:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("e" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("frames" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #615 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[1]  #615 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("frames")  #615 (line in Coconut source)
                _coconut_match_set_name_frames = _coconut_match_temp_61  #615 (line in Coconut source)
                if not _coconut_match_kwargs:  #615 (line in Coconut source)
                    _coconut_match_check_9 = True  #615 (line in Coconut source)
            if _coconut_match_check_9:  #615 (line in Coconut source)
                e = _coconut_match_set_name_e  #615 (line in Coconut source)
                result = _coconut_match_set_name_result  #615 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #615 (line in Coconut source)

                return (e, result, frames)  #615 (line in Coconut source)



        if _coconut_match_check_9 is False:  #603 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied', _coconut_match_args, _coconut_match_kwargs)  #603 (line in Coconut source)




if TYPE_CHECKING:  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], result: Result) -> Result:  #618 (line in Coconut source)

        if _coconut.isinstance(result, Done):  #620 (line in Coconut source)
            x = result.x  #620 (line in Coconut source)
            return _mapping(func, x)  #620 (line in Coconut source)
        if _coconut.isinstance(result, Blocked):  #621 (line in Coconut source)
            ivar = result.ivar  #621 (line in Coconut source)
            cont = result.cont  #621 (line in Coconut source)
            return Blocked(ivar, cont.__fmap__(func))  #621 (line in Coconut source)
        return result  #622 (line in Coconut source)


else:  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    @_coconut_match_params('0 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Result', "return": 'Result'})  #618 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #618 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #618 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #618 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #618 (line in Coconut source)
        if not _coconut_match_check_10:  #620 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #620 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #620 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1]  #620 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Done):  #620 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Done and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, Done, 'Done', 1)  #620 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #620 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_63[0]  #620 (line in Coconut source)
                        if not _coconut_match_kwargs:  #620 (line in Coconut source)
                            _coconut_match_check_10 = True  #620 (line in Coconut source)
            if _coconut_match_check_10:  #620 (line in Coconut source)
                func = _coconut_match_set_name_func  #620 (line in Coconut source)
                x = _coconut_match_set_name_x  #620 (line in Coconut source)

                return _coconut_tail_call_of(_mapping)(func, x)  #620 (line in Coconut source)

        if not _coconut_match_check_10:  #621 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #621 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #621 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1]  #621 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, Blocked):  #621 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Blocked and _coconut.len(_coconut_match_temp_64) == 2 else _coconut_match_data_fields(_coconut_match_temp_64, Blocked, 'Blocked', 2)  #621 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #621 (line in Coconut source)
                        _coconut_match_set_name_ivar = _coconut_match_temp_65[0]  #621 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_65[1]  #621 (line in Coconut source)
                        if not _coconut_match_kwargs:  #621 (line in Coconut source)
                            _coconut_match_check_10 = True  #621 (line in Coconut source)
            if _coconut_match_check_10:  #621 (line in Coconut source)
                func = _coconut_match_set_name_func  #621 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #621 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #621 (line in Coconut source)

                return Blocked(ivar, cont.__fmap__(func))  #621 (line in Coconut source)

        if not _coconut_match_check_10:  #622 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #622 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #622 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_66  #622 (line in Coconut source)
                if not _coconut_match_kwargs:  #622 (line in Coconut source)
                    _coconut_match_check_10 = True  #622 (line in Coconut source)
            if _coconut_match_check_10:  #622 (line in Coconut source)
                result = _coconut_match_set_name_result  #622 (line in Coconut source)

                return result  #622 (line in Coconut source)



        if _coconut_match_check_10 is False:  #618 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped', _coconut_match_args, _coconut_match_kwargs)  #618 (line in Coconut source)




if TYPE_CHECKING:  #625 (line in Coconut source)
    @_coconut_tco  #625 (line in Coconut source)
    def _appliedLater(e: Env, ivar: IVar[T.Any], cont: GenHaxl, result: Result) -> Result:  #625 (line in Coconut source)
        """What a function that's blocked makes of an argument."""  #625 (line in Coconut source)

        if _coconut.isinstance(result, Done):  #628 (line in Coconut source)
            x = result.x  #628 (line in Coconut source)
            return Blocked(ivar, cont.__fmap__(lambda func: func(x)))  #628 (line in Coconut source)
        # (it might still throw an exception itself, which has to come first)
        if _coconut.isinstance(result, Throw):  #630 (line in Coconut source)
            exc = result.exc  #630 (line in Coconut source)
            return Blocked(ivar, cont.__bind__(const(throwM(exc))))  #630 (line in Coconut source)
        if _coconut.isinstance(result, Blocked):  #631 (line in Coconut source)
            ivar2 = result.ivar  #631 (line in Coconut source)
            cont2 = result.cont  #631 (line in Coconut source)
            return _bothBlocked(  #631 (line in Coconut source)
                e, ivar, cont, ivar2, cont2)  #632 (line in Coconut source)
        return result  #634 (line in Coconut source)


else:  #625 (line in Coconut source)
    @_coconut_tco  #625 (line in Coconut source)
    @_coconut_match_params('0 e, ivar, cont, result', {"e": 'Env', "ivar": 'IVar[T.Any]', "cont": 'GenHaxl', "result": 'Result', "return": 'Result'})  #625 (line in Coconut source)
    def _appliedLater(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #625 (line in Coconut source)
        """What a function that's blocked makes of an argument."""  #625 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #625 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #625 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #625 (line in Coconut source)
        if not _coconut_match_check_11:  #628 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ivar" not in _coconut_match_kwargs) and ("cont" not in _coconut_match_kwargs):  #628 (line in Coconut source)
                _coconut_match_set_name_ivar = _coconut_match_args[1]  #628 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_args[2]  #628 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[3]  #628 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Done):  #628 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is Done and _coconut.len(_coconut_match_temp_67) == 1 else _coconut_match_data_fields(_coconut_match_temp_67, Done, 'Done', 1)  #628 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #628 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_68[0]  #628 (line in Coconut source)
                        if not _coconut_match_kwargs:  #628 (line in Coconut source)
                            _coconut_match_check_11 = True  #628 (line in Coconut source)
            if _coconut_match_check_11:  #628 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #628 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #628 (line in Coconut source)
                x = _coconut_match_set_name_x  #628 (line in Coconut source)

                return Blocked(ivar, cont.__fmap__(lambda func: func(x)))  #628 (line in Coconut source)


        if not _coconut_match_check_11:  #630 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ivar" not in _coconut_match_kwargs) and ("cont" not in _coconut_match_kwargs):  #630 (line in Coconut source)
                _coconut_match_set_name_ivar = _coconut_match_args[1]  #630 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_args[2]  #630 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[3]  #630 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Throw):  #630 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is Throw and _coconut.len(_coconut_match_temp_69) == 1 else _coconut_match_data_fields(_coconut_match_temp_69, Throw, 'Throw', 1)  #630 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #630 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_70[0]  #630 (line in Coconut source)
                        if not _coconut_match_kwargs:  #630 (line in Coconut source)
                            _coconut_match_check_11 = True  #630 (line in Coconut source)
            if _coconut_match_check_11:  #630 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #630 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #630 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #630 (line in Coconut source)

                return Blocked(ivar, cont.__bind__(const(throwM(exc))))  #630 (line in Coconut source)

        if not _coconut_match_check_11:  #631 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("e" not in _coconut_match_kwargs) and ("ivar" not in _coconut_match_kwargs) and ("cont" not in _coconut_match_kwargs):  #631 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #631 (line in Coconut source)
                _coconut_match_set_name_ivar = _coconut_match_args[1]  #631 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_args[2]  #631 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[3]  #631 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Blocked):  #631 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Blocked and _coconut.len(_coconut_match_temp_71) == 2 else _coconut_match_data_fields(_coconut_match_temp_71, Blocked, 'Blocked', 2)  #631 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #631 (line in Coconut source)
                        _coconut_match_set_name_ivar2 = _coconut_match_temp_72[0]  #631 (line in Coconut source)
                        _coconut_match_set_name_cont2 = _coconut_match_temp_72[1]  #631 (line in Coconut source)
                        if not _coconut_match_kwargs:  #631 (line in Coconut source)
                            _coconut_match_check_11 = True  #631 (line in Coconut source)
            if _coconut_match_check_11:  #631 (line in Coconut source)
                e = _coconut_match_set_name_e  #631 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #631 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #631 (line in Coconut source)
                ivar2 = _coconut_match_set_name_ivar2  #631 (line in Coconut source)
                cont2 = _coconut_match_set_name_cont2  #631 (line in Coconut source)

                return _coconut_tail_call_of(_bothBlocked)(  #631 (line in Coconut source)
                    e, ivar, cont, ivar2, cont2)  #632 (line in Coconut source)

        if not _coconut_match_check_11:  #634 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("result" in _coconut_match_kwargs)):  #634 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("result")  #634 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_73  #634 (line in Coconut source)
                if not _coconut_match_kwargs:  #634 (line in Coconut source)
                    _coconut_match_check_11 = True  #634 (line in Coconut source)
            if _coconut_match_check_11:  #634 (line in Coconut source)
                result = _coconut_match_set_name_result  #634 (line in Coconut source)

                return result  #634 (line in Coconut source)



        if _coconut_match_check_11 is False:  #625 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _appliedLater', _coconut_match_args, _coconut_match_kwargs)  #625 (line in Coconut source)




if TYPE_CHECKING:  #637 (line in Coconut source)
    def _bothBlocked(e: Env, ivar1: IVar[T.Any], func: GenHaxl, ivar2: IVar[T.Any], action: GenHaxl) -> Result:  #637 (line in Coconut source)
        """
    blockedBlocked
        :: Env u w
        -> IVar u w c -> Cont u w (a -> b) -> IVar u w d -> Cont u w a
        -> IO (Result u w b)
    -- if the function only has to be waited for, that can happen after getting its
    --  argument, but if there's more of it to run, then it's a job of its own,
    --  since it might make more requests
    """  #637 (line in Coconut source)

        if _coconut.isinstance(func, GenHaxl) and _coconut.isinstance(func.unHaxl, _GetIVar) and _coconut.bool():  #654 (line in Coconut source)
            _coconut_case_func_0 = func  #654 (line in Coconut source)
            return Blocked(  #654 (line in Coconut source)
                ivar2, action.__bind__(lambda x: _coconut_case_func_0.__fmap__(lambda f: f(x))))  #655 (line in Coconut source)
        if _coconut.isinstance(func, GenHaxl) and _coconut.isinstance(func.unHaxl, _Map) and _coconut.isinstance(func.unHaxl.action, GenHaxl) and _coconut.isinstance(func.unHaxl.  #657 (line in Coconut source)
            action.unHaxl,  #658 (line in Coconut source)
            _GetIVar) and _coconut.bool():  #657 (line in Coconut source)
            g = func.unHaxl.func  #657 (line in Coconut source)
            inner = func.unHaxl.action  #657 (line in Coconut source)
            return Blocked(  #657 (line in Coconut source)
                ivar2, action.__bind__(lambda x: inner.__fmap__(lambda f: g(f)(x))))  #658 (line in Coconut source)
        _coconut_case_func_1 = _coconut_sentinel  #660 (line in Coconut source)
        ivar: IVar[T.Any] = IVar()  #661 (line in Coconut source)
        addJob(e, _coconut_case_func_1, ivar, ivar1)  #662 (line in Coconut source)
        return Blocked(ivar2, action.__bind__(lambda x: getIVar(ivar).__fmap__(lambda f: f(x))))  #663 (line in Coconut source)


else:  #637 (line in Coconut source)
    @_coconut_match_params('0 e, ivar1, func, ivar2, action', {"e": 'Env', "ivar1": 'IVar[T.Any]', "func": 'GenHaxl', "ivar2": 'IVar[T.Any]', "action": 'GenHaxl', "return": 'Result'})  #637 (line in Coconut source)
    def _bothBlocked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #637 (line in Coconut source)
        """
    blockedBlocked
        :: Env u w
        -> IVar u w c -> Cont u w (a -> b) -> IVar u w d -> Cont u w a
        -> IO (Result u w b)
    -- if the function only has to be waited for, that can happen after getting its
    --  argument, but if there's more of it to run, then it's a job of its own,
    --  since it might make more requests
    """  #637 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #637 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #637 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #637 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #637 (line in Coconut source)
        if not _coconut_match_check_12:  #654 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #654 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ivar2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("action" in _coconut_match_kwargs)):  #654 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #654 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ivar2")  #654 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("action")  #654 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, GenHaxl):  #654 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_74  #654 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_data_fields(_coconut_match_temp_74, GenHaxl, 'GenHaxl', 1)  #654 (line in Coconut source)
                    _coconut_match_set_name_ivar2 = _coconut_match_temp_75  #654 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_76  #654 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #654 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_77[0]  #654 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_78, _GetIVar):  #654 (line in Coconut source)
                            _coconut_match_temp_79 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is _GetIVar and _coconut.len(_coconut_match_temp_78) == 1 else _coconut_match_data_fields(_coconut_match_temp_78, _GetIVar, '_GetIVar', 1)  #654 (line in Coconut source)
                            if _coconut_match_temp_79 is not None:  #654 (line in Coconut source)
                                if not _coconut_match_kwargs:  #654 (line in Coconut source)
                                    _coconut_match_check_12 = True  #654 (line in Coconut source)
            if _coconut_match_check_12:  #654 (line in Coconut source)
                func = _coconut_match_set_name_func  #654 (line in Coconut source)
                ivar2 = _coconut_match_set_name_ivar2  #654 (line in Coconut source)
                action = _coconut_match_set_name_action  #654 (line in Coconut source)

                return Blocked(  #654 (line in Coconut source)
                    ivar2, action.__bind__(lambda x: func.__fmap__(lambda f: f(x))))  #655 (line in Coconut source)

        if not _coconut_match_check_12:  #657 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #657 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("ivar2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("action" in _coconut_match_kwargs)):  #657 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2]  #657 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ivar2")  #657 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("action")  #657 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, GenHaxl):  #657 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_data_fields(_coconut_match_temp_80, GenHaxl, 'GenHaxl', 1)  #657 (line in Coconut source)
                    _coconut_match_set_name_ivar2 = _coconut_match_temp_81  #657 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_82  #657 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #657 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_temp_83[0]  #657 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_84, _Map):  #657 (line in Coconut source)
                            _coconut_match_temp_85 = _coconut_match_temp_84 if _coconut_type(_coconut_match_temp_84) is _Map and _coconut.len(_coconut_match_temp_84) == 2 else _coconut_match_data_fields(_coconut_match_temp_84, _Map, '_Map', 2)  #657 (line in Coconut source)
                            if _coconut_match_temp_85 is not None:  #657 (line in Coconut source)
                                _coconut_match_set_name_g = _coconut_match_temp_85[0]  #657 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_85[1]  #657 (line in Coconut source)
                                _coconut_match_temp_86 = _coconut_match_temp_85[1]  #657 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_86, GenHaxl):  #657 (line in Coconut source)
                                    _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, GenHaxl, 'GenHaxl', 1)  #657 (line in Coconut source)
                                    if _coconut_match_temp_87 is not None:  #657 (line in Coconut source)
                                        _coconut_match_temp_88 = _coconut_match_temp_87[0]  #657 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_88, _GetIVar):  #657 (line in Coconut source)
                                            _coconut_match_temp_89 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _GetIVar and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, _GetIVar, '_GetIVar', 1)  #657 (line in Coconut source)
                                            if _coconut_match_temp_89 is not None:  #657 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #657 (line in Coconut source)
                                                    _coconut_match_check_12 = True  #657 (line in Coconut source)
            if _coconut_match_check_12:  #657 (line in Coconut source)
                g = _coconut_match_set_name_g  #657 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #657 (line in Coconut source)
                ivar2 = _coconut_match_set_name_ivar2  #657 (line in Coconut source)
                action = _coconut_match_set_name_action  #657 (line in Coconut source)

                return Blocked(  #657 (line in Coconut source)
                    ivar2, action.__bind__(lambda x: inner.__fmap__(lambda f: g(f)(x))))  #658 (line in Coconut source)

        if not _coconut_match_check_12:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #660 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ivar1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ivar2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("action" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #660 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ivar1")  #660 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #660 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ivar2")  #660 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("action")  #660 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_90  #660 (line in Coconut source)
                _coconut_match_set_name_ivar1 = _coconut_match_temp_91  #660 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_92  #660 (line in Coconut source)
                _coconut_match_set_name_ivar2 = _coconut_match_temp_93  #660 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_94  #660 (line in Coconut source)
                if not _coconut_match_kwargs:  #660 (line in Coconut source)
                    _coconut_match_check_12 = True  #660 (line in Coconut source)
            if _coconut_match_check_12:  #660 (line in Coconut source)
                e = _coconut_match_set_name_e  #660 (line in Coconut source)
                ivar1 = _coconut_match_set_name_ivar1  #660 (line in Coconut source)
                func = _coconut_match_set_name_func  #660 (line in Coconut source)
                ivar2 = _coconut_match_set_name_ivar2  #660 (line in Coconut source)
                action = _coconut_match_set_name_action  #660 (line in Coconut source)

                ivar: IVar[T.Any] = IVar()  #661 (line in Coconut source)
                addJob(e, func, ivar, ivar1)  #662 (line in Coconut source)
                return Blocked(ivar2, action.__bind__(lambda x: getIVar(ivar).__fmap__(lambda f: f(x))))  #663 (line in Coconut source)



        if _coconut_match_check_12 is False:  #637 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bothBlocked', _coconut_match_args, _coconut_match_kwargs)  #637 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #666 (line in Coconut source)

def env(func: _coconut.typing.Callable[[Env[T.Any, T.Any]], _coconut_typevar_A_11]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_11]:  #666 (line in Coconut source)
    """
    env :: (Env u w -> a) -> GenHaxl u w a
    -- something from the environment: await env(.userEnv)
    """  #670 (line in Coconut source)
    return GenHaxl(lambda e: Done(func(e)))  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(env)  #666 (line in Coconut source)


def withEnv(newEnv: Env[T.Any, T.Any], action: T.Any) -> GenHaxl:  #674 (line in Coconut source)
    """
    withEnv :: Env u w -> GenHaxl u w a -> GenHaxl u w a
    -- runs a computation in a different environment
    """  #678 (line in Coconut source)
    return GenHaxl(lambda _: Enter(newEnv, action, _coconut_partial(_stillWithEnv, newEnv)))  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEnv)  #674 (line in Coconut source)


if TYPE_CHECKING:  #682 (line in Coconut source)
    def _stillWithEnv(newEnv: Env, result: Result) -> Result:  #682 (line in Coconut source)

        if _coconut.isinstance(result, Blocked):  #684 (line in Coconut source)
            ivar = result.ivar  #684 (line in Coconut source)
            cont = result.cont  #684 (line in Coconut source)
            return Blocked(ivar, withEnv(newEnv, cont))  #684 (line in Coconut source)
        return result  #685 (line in Coconut source)


# Writes:


else:  #682 (line in Coconut source)
    @_coconut_match_params('0 newEnv, result', {"newEnv": 'Env', "result": 'Result', "return": 'Result'})  #682 (line in Coconut source)
    def _stillWithEnv(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #682 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #682 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #682 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #682 (line in Coconut source)
        if not _coconut_match_check_13:  #684 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("newEnv" not in _coconut_match_kwargs):  #684 (line in Coconut source)
                _coconut_match_set_name_newEnv = _coconut_match_args[0]  #684 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1]  #684 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Blocked):  #684 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is Blocked and _coconut.len(_coconut_match_temp_95) == 2 else _coconut_match_data_fields(_coconut_match_temp_95, Blocked, 'Blocked', 2)  #684 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #684 (line in Coconut source)
                        _coconut_match_set_name_ivar = _coconut_match_temp_96[0]  #684 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_96[1]  #684 (line in Coconut source)
                        if not _coconut_match_kwargs:  #684 (line in Coconut source)
                            _coconut_match_check_13 = True  #684 (line in Coconut source)
            if _coconut_match_check_13:  #684 (line in Coconut source)
                newEnv = _coconut_match_set_name_newEnv  #684 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #684 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #684 (line in Coconut source)

                return Blocked(ivar, withEnv(newEnv, cont))  #684 (line in Coconut source)

        if not _coconut_match_check_13:  #685 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #685 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #685 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_97  #685 (line in Coconut source)
                if not _coconut_match_kwargs:  #685 (line in Coconut source)
                    _coconut_match_check_13 = True  #685 (line in Coconut source)
            if _coconut_match_check_13:  #685 (line in Coconut source)
                result = _coconut_match_set_name_result  #685 (line in Coconut source)

                return result  #685 (line in Coconut source)






        if _coconut_match_check_13 is False:  #682 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stillWithEnv', _coconut_match_args, _coconut_match_kwargs)  #682 (line in Coconut source)




_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #691 (line in Coconut source)
if TYPE_CHECKING:  #691 (line in Coconut source)
    class _coconut_type_first_WriteTree(_coconut.type_first['WriteTree']): pass  # pyright: ignore[reportMissingTypeArgument]  #691 (line in Coconut source)
class _coconut_union_WriteTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_W_3]):  #691 (line in Coconut source)
    """
    data WriteTree w = NilWrites | SomeWrite w | MergeWrites (WriteTree w) (WriteTree w)
    -- everything that was written, in order, as a tree so that adding to it is fast
    """  #695 (line in Coconut source)
    __slots__ = ()  #691 (line in Coconut source)
    if TYPE_CHECKING:  #691 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_WriteTree[_coconut.typing.Any]], ...]]'  #691 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_WriteTree[_coconut.typing.Any]]]'  #691 (line in Coconut source)
    else:  #691 (line in Coconut source)
        _coconut_union_variants = ('NilWrites', 'SomeWrite', 'MergeWrites')  #691 (line in Coconut source)

    @staticmethod  #701 (line in Coconut source)
    def __mempty__() -> WriteTree:  #702 (line in Coconut source)
        return NilWrites()  #702 (line in Coconut source)


    if TYPE_CHECKING:  #704 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[NilWrites[_coconut_typevar_W_3], SomeWrite[_coconut_typevar_W_3], MergeWrites[_coconut_typevar_W_3]], other: WriteTree[_coconut_typevar_W_3]) -> WriteTree[_coconut_typevar_W_3]:  # pyright: ignore[reportGeneralTypeIssues]  #704 (line in Coconut source)

            if _coconut.isinstance(self, NilWrites):  #706 (line in Coconut source)
                return other  #706 (line in Coconut source)
            if _coconut.isinstance(other, NilWrites):  #707 (line in Coconut source)
                return self  #707 (line in Coconut source)
            return MergeWrites(self, other)  #708 (line in Coconut source)


    else:  #704 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'WriteTree[_coconut_typevar_W_3]', "return": 'WriteTree[_coconut_typevar_W_3]'}, classdict=_coconut.locals())  #704 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #704 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #704 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #704 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #704 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #704 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #704 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #704 (line in Coconut source)
            if not _coconut_match_check_14:  #706 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #706 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #706 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[0]  #706 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #706 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_98, NilWrites):  #706 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is NilWrites and _coconut.len(_coconut_match_temp_98) == 0 else _coconut_match_data_fields(_coconut_match_temp_98, NilWrites, 'NilWrites', 0)  #706 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_99  #706 (line in Coconut source)
                        if _coconut_match_temp_100 is not None:  #706 (line in Coconut source)
                            if not _coconut_match_kwargs:  #706 (line in Coconut source)
                                _coconut_match_check_14 = True  #706 (line in Coconut source)
                if _coconut_match_check_14:  #706 (line in Coconut source)
                    other = _coconut_match_set_name_other  #706 (line in Coconut source)

                    return other  #706 (line in Coconut source)

            if not _coconut_match_check_14:  #707 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #707 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #707 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #707 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[1]  #707 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_101, NilWrites):  #707 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_match_temp_101 if _coconut_type(_coconut_match_temp_101) is NilWrites and _coconut.len(_coconut_match_temp_101) == 0 else _coconut_match_data_fields(_coconut_match_temp_101, NilWrites, 'NilWrites', 0)  #707 (line in Coconut source)
                        if _coconut_match_temp_102 is not None:  #707 (line in Coconut source)
                            if not _coconut_match_kwargs:  #707 (line in Coconut source)
                                _coconut_match_check_14 = True  #707 (line in Coconut source)
                if _coconut_match_check_14:  #707 (line in Coconut source)
                    self = _coconut_match_set_name_self  #707 (line in Coconut source)

                    return self  #707 (line in Coconut source)

            if not _coconut_match_check_14:  #708 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #708 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #708 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #708 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_103  #708 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_104  #708 (line in Coconut source)
                    if not _coconut_match_kwargs:  #708 (line in Coconut source)
                        _coconut_match_check_14 = True  #708 (line in Coconut source)
                if _coconut_match_check_14:  #708 (line in Coconut source)
                    self = _coconut_match_set_name_self  #708 (line in Coconut source)
                    other = _coconut_match_set_name_other  #708 (line in Coconut source)

                    return MergeWrites(self, other)  #708 (line in Coconut source)



            if _coconut_match_check_14 is False:  #704 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #704 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #691 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_WriteTree = _coconut.class_named(_coconut_py_str('WriteTree'))(_coconut_union_WriteTree)  #691 (line in Coconut source)
class NilWrites(_coconut_union_WriteTree[_coconut_typevar_W_3], _coconut.collections.namedtuple("NilWrites", ()), _coconut.union_variant):  #696 (line in Coconut source)
    __slots__ = ()  #696 (line in Coconut source)
    _coconut_is_data = True  #696 (line in Coconut source)
    __match_args__ = ()  #696 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #696 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #696 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #696 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #696 (line in Coconut source)
    def __eq__(self, other):  #696 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #696 (line in Coconut source)
    def __hash__(self):  #696 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #696 (line in Coconut source)
    if not TYPE_CHECKING:  #696 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #696 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #696 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #696 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #696 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #696 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #696 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #696 (line in Coconut source)

if TYPE_CHECKING:  #697 (line in Coconut source)
    class _coconut_data_tuple_SomeWrite(_coconut.typing.Tuple['_coconut_typevar_W_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_3]):  #697 (line in Coconut source)
        pass  #697 (line in Coconut source)
    class _coconut_data_fields_SomeWrite(_coconut_type_first_WriteTree, _coconut_data_tuple_SomeWrite[_coconut_typevar_W_3], _coconut.typing.Generic[_coconut_typevar_W_3]):  #697 (line in Coconut source)
        __match_args__ = ('write',)  #697 (line in Coconut source)
        def __new__(cls, write: '_coconut_typevar_W_3'):  #697 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #697 (line in Coconut source)
        @_coconut.property  #697 (line in Coconut source)
        def write(self) -> '_coconut_typevar_W_3':  #697 (line in Coconut source)
            raise _coconut.NotImplementedError()  #697 (line in Coconut source)
else:  #697 (line in Coconut source)
    class _coconut_data_fields_SomeWrite(_coconut.NamedTuple("SomeWrite", [("write", '_coconut_typevar_W_3')]), _coconut.typing.Generic[_coconut_typevar_W_3]):  #697 (line in Coconut source)
        __slots__ = ()  #697 (line in Coconut source)
class SomeWrite(_coconut_union_WriteTree[_coconut_typevar_W_3], _coconut_data_fields_SomeWrite[_coconut_typevar_W_3], _coconut.union_variant):  #697 (line in Coconut source)
    __slots__ = ()  #697 (line in Coconut source)
    _coconut_is_data = True  #697 (line in Coconut source)
    __match_args__ = ('write',)  #697 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #697 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #697 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #697 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #697 (line in Coconut source)
    def __eq__(self, other):  #697 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #697 (line in Coconut source)
    def __hash__(self):  #697 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #697 (line in Coconut source)
    if not TYPE_CHECKING:  #697 (line in Coconut source)
        write: _coconut_typevar_W_3  #697 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #697 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #697 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #697 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #697 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #697 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #697 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (write,) = _coconut.data_field_getters(1)  #697 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #697 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('write',))  #697 (line in Coconut source)
if TYPE_CHECKING:  #698 (line in Coconut source)
    class _coconut_data_tuple_MergeWrites(_coconut.typing.Tuple[_coconut.typing.Union['WriteTree[_coconut_typevar_W_3]', '_coconut_never_type_WriteTree'], 'WriteTree[_coconut_typevar_W_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_3]):  #698 (line in Coconut source)
        pass  #698 (line in Coconut source)
    class _coconut_data_fields_MergeWrites(_coconut_type_first_WriteTree, _coconut_data_tuple_MergeWrites[_coconut_typevar_W_3], _coconut.typing.Generic[_coconut_typevar_W_3]):  #698 (line in Coconut source)
        __match_args__ = ('first', 'second')  #698 (line in Coconut source)
        def __new__(cls, first: 'WriteTree[_coconut_typevar_W_3]', second: 'WriteTree[_coconut_typevar_W_3]'):  #698 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #698 (line in Coconut source)
        @_coconut.property  #698 (line in Coconut source)
        def first(self) -> 'WriteTree[_coconut_typevar_W_3]':  #698 (line in Coconut source)
            raise _coconut.NotImplementedError()  #698 (line in Coconut source)
        @_coconut.property  #698 (line in Coconut source)
        def second(self) -> 'WriteTree[_coconut_typevar_W_3]':  #698 (line in Coconut source)
            raise _coconut.NotImplementedError()  #698 (line in Coconut source)
else:  #698 (line in Coconut source)
    class _coconut_data_fields_MergeWrites(_coconut.NamedTuple("MergeWrites", [("first", 'WriteTree[_coconut_typevar_W_3]'), ("second", 'WriteTree[_coconut_typevar_W_3]')]), _coconut.typing.Generic[_coconut_typevar_W_3]):  #698 (line in Coconut source)
        __slots__ = ()  #698 (line in Coconut source)
class MergeWrites(_coconut_union_WriteTree[_coconut_typevar_W_3], _coconut_data_fields_MergeWrites[_coconut_typevar_W_3], _coconut.union_variant):  #698 (line in Coconut source)
    __slots__ = ()  #698 (line in Coconut source)
    _coconut_is_data = True  #698 (line in Coconut source)
    __match_args__ = ('first', 'second')  #698 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #698 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #698 (line in Coconut source)
    def __eq__(self, other):  #698 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #698 (line in Coconut source)
    def __hash__(self):  #698 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #698 (line in Coconut source)
    if not TYPE_CHECKING:  #698 (line in Coconut source)
        first: WriteTree[_coconut_typevar_W_3]  #698 (line in Coconut source)
        second: WriteTree[_coconut_typevar_W_3]  #698 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #698 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #698 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #698 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #698 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #698 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #698 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #698 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #698 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #698 (line in Coconut source)

if TYPE_CHECKING:  #691 (line in Coconut source)
    _coconut_never_type_WriteTree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_SomeWrite[_coconut.typing.Any], _coconut_data_tuple_MergeWrites[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #691 (line in Coconut source)
    WriteTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_WriteTree, NilWrites[_coconut_typevar_W_3], SomeWrite[_coconut_typevar_W_3], MergeWrites[_coconut_typevar_W_3]]  #691 (line in Coconut source)
else:  #691 (line in Coconut source)
    _coconut_union_WriteTree.__union_variants__ = (NilWrites, SomeWrite, MergeWrites)  #691 (line in Coconut source)
    _coconut_union_WriteTree.__union__ = _coconut_union_WriteTree  #691 (line in Coconut source)
    WriteTree = _coconut_union_WriteTree  #691 (line in Coconut source)

appendWTs = mappend  #711 (line in Coconut source)


_coconut_typevar_W_4 = _coconut.typing.TypeVar("_coconut_typevar_W_4", infer_variance=True)  #714 (line in Coconut source)

def flattenWT(writes: WriteTree[_coconut_typevar_W_4]) -> _coconut.typing.Sequence[_coconut_typevar_W_4]:  #714 (line in Coconut source)
    """
    flattenWT :: WriteTree w -> [w]
    """  #717 (line in Coconut source)
    return (list)(_flatten([writes,], ()))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenWT)  #714 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def _flatten(todo: T.Any, found: T.Any) -> _coconut.typing.Iterable[T.Any]:  #721 (line in Coconut source)
    """The writes that are in some trees, going through them from the last one."""  #722 (line in Coconut source)
    while True:  #721 (line in Coconut source)
        if not todo:  #723 (line in Coconut source)
            return _coconut_tail_call_of(_unlinked)(found)  #724 (line in Coconut source)
        *rest, tree = todo  #725 (line in Coconut source)
        _coconut_case_match_to_5 = tree  #726 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #727 (line in Coconut source)
        if TYPE_CHECKING:  #727 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #727 (line in Coconut source)
            _coconut_match_set_name_first = _coconut.unmatched  #727 (line in Coconut source)
            _coconut_match_set_name_second = _coconut.unmatched  #727 (line in Coconut source)
            first = _coconut.unmatched  #727 (line in Coconut source)
            second = _coconut.unmatched  #727 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, MergeWrites):  #727 (line in Coconut source)
            _coconut_match_temp_105 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is MergeWrites and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, MergeWrites, 'MergeWrites', 2)  #727 (line in Coconut source)
            if _coconut_match_temp_105 is not None:  #727 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_105[0]  #727 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_match_temp_105[1]  #727 (line in Coconut source)
                _coconut_case_match_check_5 = True  #727 (line in Coconut source)
        if _coconut_case_match_check_5:  #727 (line in Coconut source)
            first = _coconut_match_set_name_first  #727 (line in Coconut source)
            second = _coconut_match_set_name_second  #727 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #727 (line in Coconut source)
            try:  #728 (line in Coconut source)
                _coconut_tre_check_0 = _flatten is _coconut_recursive_func_1  #728 (line in Coconut source)
            except _coconut.NameError:  #728 (line in Coconut source)
                _coconut_tre_check_0 = False  #728 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #728 (line in Coconut source)
                (todo, found,) = ([*rest, first, second], found,)  #728 (line in Coconut source)
                continue  #728 (line in Coconut source)
            else:  #728 (line in Coconut source)
                return _coconut_tail_call_of(_flatten)([*rest, first, second], found)  #728 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #729 (line in Coconut source)
            if TYPE_CHECKING:  #729 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #729 (line in Coconut source)
                _coconut_match_set_name_write = _coconut.unmatched  #729 (line in Coconut source)
                write = _coconut.unmatched  #729 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, SomeWrite):  #729 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is SomeWrite and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, SomeWrite, 'SomeWrite', 1)  #729 (line in Coconut source)
                if _coconut_match_temp_106 is not None:  #729 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_106[0]  #729 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #729 (line in Coconut source)
            if _coconut_case_match_check_5:  #729 (line in Coconut source)
                write = _coconut_match_set_name_write  #729 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #729 (line in Coconut source)
                try:  #730 (line in Coconut source)
                    _coconut_tre_check_0 = _flatten is _coconut_recursive_func_1  #730 (line in Coconut source)
                except _coconut.NameError:  #730 (line in Coconut source)
                    _coconut_tre_check_0 = False  #730 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #730 (line in Coconut source)
                    (todo, found,) = (rest, (write, found),)  #730 (line in Coconut source)
                    continue  #730 (line in Coconut source)
                else:  #730 (line in Coconut source)
                    return _coconut_tail_call_of(_flatten)(rest, (write, found))  #730 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #731 (line in Coconut source)
            # (it's mempty if nothing was written at all)
            try:  #733 (line in Coconut source)
                _coconut_tre_check_0 = _flatten is _coconut_recursive_func_1  #733 (line in Coconut source)
            except _coconut.NameError:  #733 (line in Coconut source)
                _coconut_tre_check_0 = False  #733 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #733 (line in Coconut source)
                (todo, found,) = (rest, found,)  #733 (line in Coconut source)
                continue  #733 (line in Coconut source)
            else:  #733 (line in Coconut source)
                return _coconut_tail_call_of(_flatten)(rest, found)  #733 (line in Coconut source)

        return None  #721 (line in Coconut source)

_coconut_recursive_func_1 = _flatten  #721 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flatten)  #721 (line in Coconut source)


def _unlinked(linked: T.Any) -> _coconut.typing.Iterable[T.Any]:  #736 (line in Coconut source)
    return ((map)(_coconut.operator.itemgetter((0)),  #739 (line in Coconut source)
        (takewhile)(bool,  #738 (line in Coconut source)
        iterate((_coconut.operator.itemgetter((1))), linked))))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #736 (line in Coconut source)


if TYPE_CHECKING:  #743 (line in Coconut source)
    _coconut_typevar_W_5 = _coconut.typing.TypeVar("_coconut_typevar_W_5", infer_variance=True)  #743 (line in Coconut source)
    def mapWriteTree(func: _coconut.typing.Callable[[_coconut_typevar_W_5], _coconut_typevar_W_5], writes: WriteTree[_coconut_typevar_W_5]) -> WriteTree[_coconut_typevar_W_5]:  #743 (line in Coconut source)
        """
    mapWriteTree :: (w -> w) -> WriteTree w -> WriteTree w
    """  #743 (line in Coconut source)

        return reduce(  #748 (line in Coconut source)
            mappend, (SomeWrite(func(w)) for w in flattenWT(writes)), NilWrites())  #749 (line in Coconut source)


else:  #743 (line in Coconut source)
    @_coconut_match_params('0 func, writes')  #743 (line in Coconut source)
    def mapWriteTree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #743 (line in Coconut source)
        """
    mapWriteTree :: (w -> w) -> WriteTree w -> WriteTree w
    """  #743 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #743 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #743 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #743 (line in Coconut source)
        if not _coconut_match_check_15:  #748 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("writes" in _coconut_match_kwargs)):  #748 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #748 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("writes")  #748 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_107  #748 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_108  #748 (line in Coconut source)
                if not _coconut_match_kwargs:  #748 (line in Coconut source)
                    _coconut_match_check_15 = True  #748 (line in Coconut source)
            if _coconut_match_check_15:  #748 (line in Coconut source)
                func = _coconut_match_set_name_func  #748 (line in Coconut source)
                writes = _coconut_match_set_name_writes  #748 (line in Coconut source)

                return reduce(  #748 (line in Coconut source)
                    mappend, (SomeWrite(func(w)) for w in flattenWT(writes)), NilWrites())  #749 (line in Coconut source)



        if _coconut_match_check_15 is False:  #743 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapWriteTree[W]', _coconut_match_args, _coconut_match_kwargs)  #743 (line in Coconut source)




def write(writes: T.Any) -> GenHaxl[T.Any, T.Any, Unit]:  #753 (line in Coconut source)
    """
    write :: Monoid w => w -> GenHaxl u w ()
    """  #756 (line in Coconut source)
    return GenHaxl(lambda e: Done(logWrites(e, writes)))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #753 (line in Coconut source)


def writeNoMemo(writes: T.Any) -> GenHaxl[T.Any, T.Any, Unit]:  #760 (line in Coconut source)
    """
    writeNoMemo :: Monoid w => w -> GenHaxl u w ()
    """  #763 (line in Coconut source)
    return GenHaxl(lambda e: Done(modifyRef(e.writeLogsRefNoMemo, (_coconut_complex_partial(mappend, {1: writes}, 2, ())))))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeNoMemo)  #760 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def tellWrite(x: T.Any) -> GenHaxl[T.Any, T.Any, Unit]:  #767 (line in Coconut source)
    """
    tellWrite :: w -> GenHaxl u (WriteTree w) ()
    -- writes something, for runHaxlWithWrites. If it's in a memoized computation,
    --  that's again every time that the computation's result is used
    """  #772 (line in Coconut source)
    return _coconut_tail_call_of(write)(SomeWrite(x))  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tellWrite)  #767 (line in Coconut source)


@_coconut_tco  #776 (line in Coconut source)
def tellWriteNoMemo(x: T.Any) -> GenHaxl[T.Any, T.Any, Unit]:  #776 (line in Coconut source)
    """
    tellWriteNoMemo :: w -> GenHaxl u (WriteTree w) ()
    -- writes something only when it really happens, even if it's in a memoized computation
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(writeNoMemo)(SomeWrite(x))  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tellWriteNoMemo)  #776 (line in Coconut source)


def mapWrites(func: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> GenHaxl:  #784 (line in Coconut source)
    """
    mapWrites :: Monoid w => (w -> w) -> GenHaxl u w a -> GenHaxl u w a
    -- changes everything that a computation writes: mapWrites(mapWriteTree$(f), action)
    """  #788 (line in Coconut source)
    return GenHaxl(lambda e: _mappingWrites(func, action, e, e.with_(  #789 (line in Coconut source)
        writeLogsRef=newRef(mempty), writeLogsRefNoMemo=newRef(mempty))))  #790 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWrites)  #784 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #794 (line in Coconut source)

@_coconut_tco  #794 (line in Coconut source)
def newRef(x: _coconut_typevar_A_12) -> IORef[_coconut_typevar_A_12]:  #794 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(newIORef(x))  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newRef)  #794 (line in Coconut source)


def _mappingWrites(  #797 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #798 (line in Coconut source)
    action: T.Any,  #799 (line in Coconut source)
    outer: Env,  #800 (line in Coconut source)
    inner: Env  #801 (line in Coconut source)
    ) -> Result:  #802 (line in Coconut source)
    return Enter(inner, action, _coconut_partial(_mappedWrites, func, outer, inner))  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mappingWrites)  #797 (line in Coconut source)


if TYPE_CHECKING:  #806 (line in Coconut source)
    def _mappedWrites(func: _coconut.typing.Callable[[T.Any], T.Any], outer: Env, inner: Env, result: Result) -> Result:  #806 (line in Coconut source)

        if _coconut.isinstance(result, Blocked):  #808 (line in Coconut source)
            ivar = result.ivar  #808 (line in Coconut source)
            cont = result.cont  #808 (line in Coconut source)
            return Blocked(  #808 (line in Coconut source)
                ivar, GenHaxl(lambda _: _mappingWrites(func, cont, outer, inner)))  #809 (line in Coconut source)
        _moveWrites(func, inner.writeLogsRef, outer.writeLogsRef)  #812 (line in Coconut source)
        _moveWrites(func, inner.writeLogsRefNoMemo, outer.writeLogsRefNoMemo)  #813 (line in Coconut source)
        return result  #814 (line in Coconut source)


else:  #806 (line in Coconut source)
    @_coconut_match_params('0 func, outer, inner, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "outer": 'Env', "inner": 'Env', "result": 'Result', "return": 'Result'})  #806 (line in Coconut source)
    def _mappedWrites(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #806 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #806 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #806 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #806 (line in Coconut source)
        if not _coconut_match_check_16:  #808 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("func" not in _coconut_match_kwargs) and ("outer" not in _coconut_match_kwargs) and ("inner" not in _coconut_match_kwargs):  #808 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #808 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_args[1]  #808 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_args[2]  #808 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[3]  #808 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_109, Blocked):  #808 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_temp_109 if _coconut_type(_coconut_match_temp_109) is Blocked and _coconut.len(_coconut_match_temp_109) == 2 else _coconut_match_data_fields(_coconut_match_temp_109, Blocked, 'Blocked', 2)  #808 (line in Coconut source)
                    if _coconut_match_temp_110 is not None:  #808 (line in Coconut source)
                        _coconut_match_set_name_ivar = _coconut_match_temp_110[0]  #808 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_110[1]  #808 (line in Coconut source)
                        if not _coconut_match_kwargs:  #808 (line in Coconut source)
                            _coconut_match_check_16 = True  #808 (line in Coconut source)
            if _coconut_match_check_16:  #808 (line in Coconut source)
                func = _coconut_match_set_name_func  #808 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #808 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #808 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #808 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #808 (line in Coconut source)

                return Blocked(  #808 (line in Coconut source)
                    ivar, GenHaxl(lambda _: _mappingWrites(func, cont, outer, inner)))  #809 (line in Coconut source)

        if not _coconut_match_check_16:  #811 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("outer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("inner" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("result" in _coconut_match_kwargs)):  #811 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #811 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("outer")  #811 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("inner")  #811 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("result")  #811 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_111  #811 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_temp_112  #811 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_113  #811 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_114  #811 (line in Coconut source)
                if not _coconut_match_kwargs:  #811 (line in Coconut source)
                    _coconut_match_check_16 = True  #811 (line in Coconut source)
            if _coconut_match_check_16:  #811 (line in Coconut source)
                func = _coconut_match_set_name_func  #811 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #811 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #811 (line in Coconut source)
                result = _coconut_match_set_name_result  #811 (line in Coconut source)

                _moveWrites(func, inner.writeLogsRef, outer.writeLogsRef)  #812 (line in Coconut source)
                _moveWrites(func, inner.writeLogsRefNoMemo, outer.writeLogsRefNoMemo)  #813 (line in Coconut source)
                return result  #814 (line in Coconut source)



        if _coconut_match_check_16 is False:  #806 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappedWrites', _coconut_match_args, _coconut_match_kwargs)  #806 (line in Coconut source)




@_coconut_tco  #817 (line in Coconut source)
def _moveWrites(func: _coconut.typing.Callable[[T.Any], T.Any], old: IORef[T.Any], new: IORef[T.Any]) -> Unit:  #817 (line in Coconut source)
    _coconut_where_writes_0 = readRef(old)  #820 (line in Coconut source)


    # Exceptions:


    if (isinstance)(_coconut_where_writes_0, Mempty):  #818 (line in Coconut source)
        return ()  #818 (line in Coconut source)
    return _coconut_tail_call_of(modifyRef)(new, (_coconut_complex_partial(mappend, {1: func(_coconut_where_writes_0)}, 2, ())))  #818 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moveWrites)  #817 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def throw(exc: BaseException) -> GenHaxl:  #826 (line in Coconut source)
    """
    throw :: Exception e => e -> GenHaxl u w a
    """  #829 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl.__throwM__)(exc)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #826 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #833 (line in Coconut source)

def unsafeLiftIO(io: IO[_coconut_typevar_A_13]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_13]:  #833 (line in Coconut source)
    """
    unsafeLiftIO :: IO a -> GenHaxl u w a
    -- does something in IO, which had better not matter to the results: other
    --  computations can happen before it or after it, or it may never happen
    """  #838 (line in Coconut source)
    return GenHaxl(lambda _: Done(unIO(io)))  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeLiftIO)  #833 (line in Coconut source)


def unsafeToHaxlException(action: T.Any) -> GenHaxl:  #842 (line in Coconut source)
    """
    unsafeToHaxlException :: GenHaxl u w a -> GenHaxl u w a
    -- turns exceptions of IO into ones that can be caught
    """  #846 (line in Coconut source)
    return GenHaxl(lambda e: Enter(e, action, _toThrow))  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeToHaxlException)  #842 (line in Coconut source)


if TYPE_CHECKING:  #850 (line in Coconut source)
    def _toThrow(result: Result) -> Result:  #850 (line in Coconut source)

        if _coconut.isinstance(result, Raised):  #852 (line in Coconut source)
            exc = result.exc  #852 (line in Coconut source)
            return Throw(exc)  #852 (line in Coconut source)
        if _coconut.isinstance(result, Blocked):  #853 (line in Coconut source)
            ivar = result.ivar  #853 (line in Coconut source)
            cont = result.cont  #853 (line in Coconut source)
            return Blocked(ivar, unsafeToHaxlException(cont))  #853 (line in Coconut source)
        return result  #854 (line in Coconut source)


else:  #850 (line in Coconut source)
    @_coconut_match_params('0 result', {"result": 'Result', "return": 'Result'})  #850 (line in Coconut source)
    def _toThrow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #850 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #850 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #850 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #850 (line in Coconut source)
        if not _coconut_match_check_17:  #852 (line in Coconut source)
            if _coconut_match_args_len == 1:  #852 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0]  #852 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_115, Raised):  #852 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_temp_115 if _coconut_type(_coconut_match_temp_115) is Raised and _coconut.len(_coconut_match_temp_115) == 1 else _coconut_match_data_fields(_coconut_match_temp_115, Raised, 'Raised', 1)  #852 (line in Coconut source)
                    if _coconut_match_temp_116 is not None:  #852 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_116[0]  #852 (line in Coconut source)
                        if not _coconut_match_kwargs:  #852 (line in Coconut source)
                            _coconut_match_check_17 = True  #852 (line in Coconut source)
            if _coconut_match_check_17:  #852 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #852 (line in Coconut source)

                return Throw(exc)  #852 (line in Coconut source)

        if not _coconut_match_check_17:  #853 (line in Coconut source)
            if _coconut_match_args_len == 1:  #853 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0]  #853 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_117, Blocked):  #853 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_temp_117 if _coconut_type(_coconut_match_temp_117) is Blocked and _coconut.len(_coconut_match_temp_117) == 2 else _coconut_match_data_fields(_coconut_match_temp_117, Blocked, 'Blocked', 2)  #853 (line in Coconut source)
                    if _coconut_match_temp_118 is not None:  #853 (line in Coconut source)
                        _coconut_match_set_name_ivar = _coconut_match_temp_118[0]  #853 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_118[1]  #853 (line in Coconut source)
                        if not _coconut_match_kwargs:  #853 (line in Coconut source)
                            _coconut_match_check_17 = True  #853 (line in Coconut source)
            if _coconut_match_check_17:  #853 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #853 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #853 (line in Coconut source)

                return Blocked(ivar, unsafeToHaxlException(cont))  #853 (line in Coconut source)

        if not _coconut_match_check_17:  #854 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #854 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #854 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_119  #854 (line in Coconut source)
                if not _coconut_match_kwargs:  #854 (line in Coconut source)
                    _coconut_match_check_17 = True  #854 (line in Coconut source)
            if _coconut_match_check_17:  #854 (line in Coconut source)
                result = _coconut_match_set_name_result  #854 (line in Coconut source)

                return result  #854 (line in Coconut source)



        if _coconut_match_check_17 is False:  #850 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _toThrow', _coconut_match_args, _coconut_match_kwargs)  #850 (line in Coconut source)




@_coconut_tco  #857 (line in Coconut source)
def tryToHaxlException(action: T.Any) -> GenHaxl:  #857 (line in Coconut source)
    """
    tryToHaxlException :: GenHaxl u w a -> GenHaxl u w (Either HaxlException a)
    -- catches every exception, and even those of IO
    """  #861 (line in Coconut source)
    return _coconut_tail_call_of(unsafeToHaxlException(action).__fmap__(Right).__catch__)(  #862 (line in Coconut source)
        lambda exc: pure(Left(asHaxlException(exc))))  #863 (line in Coconut source)


# Dumping the cache:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryToHaxlException)  #857 (line in Coconut source)


@_coconut_tco  #870 (line in Coconut source)
def _cachedResult(item: DataCacheItem) -> IO[Maybe[Either[BaseException, T.Any]]]:  #870 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _resultNow(item.ivar.contents))  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cachedResult)  #870 (line in Coconut source)


if TYPE_CHECKING:  #874 (line in Coconut source)
    @_coconut_tco  #874 (line in Coconut source)
    def _resultNow(contents: IVarContents[T.Any]) -> Maybe[Either[BaseException, T.Any]]:  #874 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #874 (line in Coconut source)
            if _coconut.isinstance(contents, IVarEmpty):  #874 (line in Coconut source)
                pass  #874 (line in Coconut source)
            elif _coconut.isinstance(contents, IVarFull):  #874 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = contents[0]  #874 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, Ok) or _coconut.isinstance(_coconut_exhaustiveness_field_0, ThrowHaxl) or _coconut.isinstance(_coconut_exhaustiveness_field_0, ThrowIO):  #874 (line in Coconut source)
                    pass  #874 (line in Coconut source)
                else:  #874 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #874 (line in Coconut source)
            else:  #874 (line in Coconut source)
                _coconut.match_must_be_total(contents)  #874 (line in Coconut source)
        if _coconut.isinstance(contents, IVarFull) and _coconut.isinstance(contents.result, Ok) and _coconut.bool():  #876 (line in Coconut source)
            x = contents.result.x  #876 (line in Coconut source)
            return Just(Right(x))  #876 (line in Coconut source)
        if _coconut.isinstance(contents, IVarFull) and _coconut.isinstance(contents.result, ThrowHaxl) and _coconut.bool():  #877 (line in Coconut source)
            _coconut_case_exc_2 = contents.result.exc  #877 (line in Coconut source)
            return Just(Left(_coconut_case_exc_2))  #877 (line in Coconut source)
        if _coconut.isinstance(contents, IVarFull) and _coconut.isinstance(contents.result, ThrowIO) and _coconut.bool():  #878 (line in Coconut source)
            _coconut_case_exc_3 = contents.result.exc  #878 (line in Coconut source)
            return Just(Left(_coconut_case_exc_3))  #878 (line in Coconut source)
        if _coconut.isinstance(contents, IVarEmpty):  #879 (line in Coconut source)
            return nothing  #879 (line in Coconut source)


        raise _coconut.NotImplementedError  #874 (line in Coconut source)
else:  #874 (line in Coconut source)
    @_coconut_tco  #874 (line in Coconut source)
    @_coconut_match_params('1 contents', {"contents": 'IVarContents[T.Any]', "return": 'Maybe[Either[BaseException, T.Any]]'})  #874 (line in Coconut source)
    def _resultNow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #874 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #874 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #874 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #874 (line in Coconut source)
        if not _coconut_match_check_18:  #876 (line in Coconut source)
            if not TYPE_CHECKING:  #876 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], IVarFull)) if _coconut_match_args_len == 1 else False  #876 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #876 (line in Coconut source)
                if _coconut_match_args_len == 1:  #876 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0]  #876 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_120, IVarFull)):  #876 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_temp_120 if _coconut_type(_coconut_match_temp_120) is IVarFull and _coconut.len(_coconut_match_temp_120) == 1 else _coconut_match_data_fields(_coconut_match_temp_120, IVarFull, 'IVarFull', 1)  #876 (line in Coconut source)
                        if _coconut_match_temp_121 is not None:  #876 (line in Coconut source)
                            _coconut_match_temp_122 = _coconut_match_temp_121[0]  #876 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_122, Ok):  #876 (line in Coconut source)
                                _coconut_match_temp_123 = _coconut_match_temp_122 if _coconut_type(_coconut_match_temp_122) is Ok and _coconut.len(_coconut_match_temp_122) == 2 else _coconut_match_data_fields(_coconut_match_temp_122, Ok, 'Ok', 2)  #876 (line in Coconut source)
                                if _coconut_match_temp_123 is not None:  #876 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_123[0]  #876 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #876 (line in Coconut source)
                                        _coconut_match_check_18 = True  #876 (line in Coconut source)
                if _coconut_match_check_18:  #876 (line in Coconut source)
                    x = _coconut_match_set_name_x  #876 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Right(x))  #876 (line in Coconut source)

        if not _coconut_match_check_18:  #877 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #877 (line in Coconut source)
                if _coconut_match_args_len == 1:  #877 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[0]  #877 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_124, IVarFull)):  #877 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is IVarFull and _coconut.len(_coconut_match_temp_124) == 1 else _coconut_match_data_fields(_coconut_match_temp_124, IVarFull, 'IVarFull', 1)  #877 (line in Coconut source)
                        if _coconut_match_temp_125 is not None:  #877 (line in Coconut source)
                            _coconut_match_temp_126 = _coconut_match_temp_125[0]  #877 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_126, ThrowHaxl):  #877 (line in Coconut source)
                                _coconut_match_temp_127 = _coconut_match_temp_126 if _coconut_type(_coconut_match_temp_126) is ThrowHaxl and _coconut.len(_coconut_match_temp_126) == 2 else _coconut_match_data_fields(_coconut_match_temp_126, ThrowHaxl, 'ThrowHaxl', 2)  #877 (line in Coconut source)
                                if _coconut_match_temp_127 is not None:  #877 (line in Coconut source)
                                    _coconut_match_set_name_exc = _coconut_match_temp_127[0]  #877 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #877 (line in Coconut source)
                                        _coconut_match_check_18 = True  #877 (line in Coconut source)
                if _coconut_match_check_18:  #877 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #877 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Left(exc))  #877 (line in Coconut source)

        if not _coconut_match_check_18:  #878 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #878 (line in Coconut source)
                if _coconut_match_args_len == 1:  #878 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_args[0]  #878 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_128, IVarFull)):  #878 (line in Coconut source)
                        _coconut_match_temp_129 = _coconut_match_temp_128 if _coconut_type(_coconut_match_temp_128) is IVarFull and _coconut.len(_coconut_match_temp_128) == 1 else _coconut_match_data_fields(_coconut_match_temp_128, IVarFull, 'IVarFull', 1)  #878 (line in Coconut source)
                        if _coconut_match_temp_129 is not None:  #878 (line in Coconut source)
                            _coconut_match_temp_130 = _coconut_match_temp_129[0]  #878 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_130, ThrowIO):  #878 (line in Coconut source)
                                _coconut_match_temp_131 = _coconut_match_temp_130 if _coconut_type(_coconut_match_temp_130) is ThrowIO and _coconut.len(_coconut_match_temp_130) == 1 else _coconut_match_data_fields(_coconut_match_temp_130, ThrowIO, 'ThrowIO', 1)  #878 (line in Coconut source)
                                if _coconut_match_temp_131 is not None:  #878 (line in Coconut source)
                                    _coconut_match_set_name_exc = _coconut_match_temp_131[0]  #878 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #878 (line in Coconut source)
                                        _coconut_match_check_18 = True  #878 (line in Coconut source)
                if _coconut_match_check_18:  #878 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #878 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Left(exc))  #878 (line in Coconut source)

        if not _coconut_match_check_18:  #879 (line in Coconut source)
            if _coconut_match_args_len == 1:  #879 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #879 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, IVarEmpty):  #879 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_temp_132 if _coconut_type(_coconut_match_temp_132) is IVarEmpty and _coconut.len(_coconut_match_temp_132) == 1 else _coconut_match_data_fields(_coconut_match_temp_132, IVarEmpty, 'IVarEmpty', 1)  #879 (line in Coconut source)
                    if _coconut_match_temp_133 is not None:  #879 (line in Coconut source)
                        if not _coconut_match_kwargs:  #879 (line in Coconut source)
                            _coconut_match_check_18 = True  #879 (line in Coconut source)
            if _coconut_match_check_18:  #879 (line in Coconut source)

                return nothing  #879 (line in Coconut source)



        if _coconut_match_check_18 is False:  #874 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resultNow', _coconut_match_args, _coconut_match_kwargs)  #874 (line in Coconut source)




def dumpCacheAsHaskellFn(  #882 (line in Coconut source)
    name: str,  #883 (line in Coconut source)
    type_: str,  #884 (line in Coconut source)
    cacheFn: str  #885 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, str]:  #886 (line in Coconut source)
    """
    dumpCacheAsHaskellFn :: String -> String -> String -> GenHaxl u w String
    """  #889 (line in Coconut source)
    return GenHaxl(lambda e: Done("\n".join([  #890 (line in Coconut source)
        f"{name} :: {type_}",  #891 (line in Coconut source)
        f"{name} = do",  #892 (line in Coconut source)
        *["  " + line for line in _dumped(e, cacheFn) or ["return ()",]],  #893 (line in Coconut source)
        ""])))  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dumpCacheAsHaskellFn)  #882 (line in Coconut source)


def _dumped(e: Env, cacheFn: str) -> _coconut.typing.Sequence[str]:  #898 (line in Coconut source)
    return [f"{cacheFn} ({req}) ({_dumpedResult(result)})"  #899 (line in Coconut source)
        for _, entries in unIO(showCache(e.dataCache, _cachedResult))  #900 (line in Coconut source)
        for req, result in entries]  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumped)  #898 (line in Coconut source)


if TYPE_CHECKING:  #905 (line in Coconut source)
    def _dumpedResult(result: Either[BaseException, str]) -> str:  #905 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #905 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #905 (line in Coconut source)
                pass  #905 (line in Coconut source)
            else:  #905 (line in Coconut source)
                _coconut.match_must_be_total(result)  #905 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #907 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #908 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #907 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #907 (line in Coconut source)
            return f"except ({show(exc)})"  #907 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #908 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #908 (line in Coconut source)
            return f"Right ({x})"  #908 (line in Coconut source)


        #: dumpCacheAsHaskell :: GenHaxl u w String
        #: -- a Haskell program that puts everything that was fetched into the cache
        raise _coconut.NotImplementedError  #905 (line in Coconut source)
else:  #905 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, str]', "return": 'str'})  #905 (line in Coconut source)
    def _dumpedResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #905 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #905 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #905 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #905 (line in Coconut source)
        if not _coconut_match_check_19:  #907 (line in Coconut source)
            if _coconut_match_args_len == 1:  #907 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0]  #907 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_134, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #907 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_134, Left, 'Left', 1)  # type: _coconut_matched_fields  #907 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #907 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_135[0]  #907 (line in Coconut source)
                        if not _coconut_match_kwargs:  #907 (line in Coconut source)
                            _coconut_match_check_19 = True  #907 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_135 is None:  #907 (line in Coconut source)
                        _coconut_match_check_19 = None  #907 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_134, Left, 'Left', 1, ())  #907 (line in Coconut source)
            if _coconut_match_check_19:  #907 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #907 (line in Coconut source)

                return f"except ({show(exc)})"  #907 (line in Coconut source)

        if not _coconut_match_check_19:  #908 (line in Coconut source)
            if _coconut_match_args_len == 1:  #908 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0]  #908 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #908 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_fields(_coconut_match_temp_136, Right, 'Right', 1)  # type: _coconut_matched_fields  #908 (line in Coconut source)
                    if _coconut_match_temp_137 is not None:  #908 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_137[0]  #908 (line in Coconut source)
                        if not _coconut_match_kwargs:  #908 (line in Coconut source)
                            _coconut_match_check_19 = True  #908 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_137 is None:  #908 (line in Coconut source)
                        _coconut_match_check_19 = None  #908 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_136, Right, 'Right', 1, ())  #908 (line in Coconut source)
            if _coconut_match_check_19:  #908 (line in Coconut source)
                x = _coconut_match_set_name_x  #908 (line in Coconut source)

                return f"Right ({x})"  #908 (line in Coconut source)





        if not _coconut_match_check_19:  #905 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dumpedResult', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_19 is None and _coconut_match_left_out_3)  #905 (line in Coconut source)




dumpCacheAsHaskell: GenHaxl[T.Any, T.Any, str] = dumpCacheAsHaskellFn(  #913 (line in Coconut source)
    "loadCache", "GenHaxl u w ()", "cacheRequest")  #914 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #913 (line in Coconut source)


#: the same as dumpCacheAsHaskell, but in Coconut: a function called loadCache,
#:  for running a computation again just as it was, without its data sources
dumpCacheAsCoconut: GenHaxl[T.Any, T.Any, str] = GenHaxl(lambda e: Done("\n".join([  #920 (line in Coconut source)
    "@do",  #921 (line in Coconut source)
    "async def loadCache() -> GenHaxl:", *[  #922 (line in Coconut source)
        f"    await cacheRequest({entry.req!r}, {result!r})"  #924 (line in Coconut source)
        for entry in e.dataCache.table.values()  #925 (line in Coconut source)
        for result in _resultNow(entry.item.ivar.contents)],  #926 (line in Coconut source)
    "    return pure(())",  #928 (line in Coconut source)
    ""])))  #929 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #920 (line in Coconut source)


__all__ = [  #933 (line in Coconut source)
    "initEnvWithData",  #934 (line in Coconut source)
    "sanitizeEnv",  #935 (line in Coconut source)
    "ResultVal",  #936 (line in Coconut source)
    "Ok",  #937 (line in Coconut source)
    "ThrowHaxl",  #938 (line in Coconut source)
    "ThrowIO",  #939 (line in Coconut source)
    "eitherToResult",  #940 (line in Coconut source)
    "eitherToResultThrowIO",  #941 (line in Coconut source)
    "Job",  #942 (line in Coconut source)
    "JobList",  #943 (line in Coconut source)
    "appendJobList",  #944 (line in Coconut source)
    "jobsOf",  #945 (line in Coconut source)
    "IVarContents",  #946 (line in Coconut source)
    "IVarFull",  #947 (line in Coconut source)
    "IVarEmpty",  #948 (line in Coconut source)
    "IVar",  #949 (line in Coconut source)
    "addJob",  #950 (line in Coconut source)
    "putIVar",  #951 (line in Coconut source)
    "CompleteReq",  #952 (line in Coconut source)
    "ProfileCurrent",  #953 (line in Coconut source)
    "DataCacheItem",  #954 (line in Coconut source)
    "DataCacheLookup",  #955 (line in Coconut source)
    "Caches",  #956 (line in Coconut source)
    "Env",  #957 (line in Coconut source)
    "caches",  #958 (line in Coconut source)
    "initEnv",  #959 (line in Coconut source)
    "emptyEnv",  #960 (line in Coconut source)
    "readRef",  #961 (line in Coconut source)
    "writeRef",  #962 (line in Coconut source)
    "modifyRef",  #963 (line in Coconut source)
    "atomicModifyRef",  #964 (line in Coconut source)
    "nextId",  #965 (line in Coconut source)
    "nextCallId",  #966 (line in Coconut source)
    "Result",  #967 (line in Coconut source)
    "Done",  #968 (line in Coconut source)
    "Throw",  #969 (line in Coconut source)
    "Raised",  #970 (line in Coconut source)
    "Blocked",  #971 (line in Coconut source)
    "Enter",  #972 (line in Coconut source)
    "GenHaxl",  #973 (line in Coconut source)
    "nullHaxl",  #974 (line in Coconut source)
    "asHaxl",  #975 (line in Coconut source)
    "both",  #976 (line in Coconut source)
    "getIVar",  #977 (line in Coconut source)
    "done",  #978 (line in Coconut source)
    "getIVarWithWrites",  #979 (line in Coconut source)
    "writesOf",  #980 (line in Coconut source)
    "logWrites",  #981 (line in Coconut source)
    "raising",  #982 (line in Coconut source)
    "runStep",  #983 (line in Coconut source)
    "env",  #984 (line in Coconut source)
    "withEnv",  #985 (line in Coconut source)
    "WriteTree",  #986 (line in Coconut source)
    "NilWrites",  #987 (line in Coconut source)
    "SomeWrite",  #988 (line in Coconut source)
    "MergeWrites",  #989 (line in Coconut source)
    "appendWTs",  #990 (line in Coconut source)
    "flattenWT",  #991 (line in Coconut source)
    "mapWriteTree",  #992 (line in Coconut source)
    "write",  #993 (line in Coconut source)
    "writeNoMemo",  #994 (line in Coconut source)
    "tellWrite",  #995 (line in Coconut source)
    "tellWriteNoMemo",  #996 (line in Coconut source)
    "mapWrites",  #997 (line in Coconut source)
    "newRef",  #998 (line in Coconut source)
    "throw",  #999 (line in Coconut source)
    "unsafeLiftIO",  #1000 (line in Coconut source)
    "unsafeToHaxlException",  #1001 (line in Coconut source)
    "tryToHaxlException",  #1002 (line in Coconut source)
    "dumpCacheAsHaskellFn",  #1003 (line in Coconut source)
    "dumpCacheAsHaskell",  #1004 (line in Coconut source)
    "dumpCacheAsCoconut"]  #1005 (line in Coconut source)
