#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbeb3c4ce

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Control/Unification/IntVar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Unification.IntVar (the unification-fd package): unification with variables that are
numbers, whose terms are in a map. That can go back to how it was, so this is the one to use
with searches (over Logic, say).

    runIdentity(evalIntBindingT(freeVar.__bind__(lookupVar))) == nothing
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base import inttree  #11 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.base.show import showString  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.State import execStateT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #17 (line in Coconut source)
from prelude.Control.Unification.Types import Term  #18 (line in Coconut source)


@deriving(Ord, Read)  #21 (line in Coconut source)
class IntVar(_coconut.NamedTuple("IntVar", [("number", 'int')])):  #22 (line in Coconut source)
    """
    newtype IntVar = IntVar Int
    """  #25 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('number',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        number: int  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __getVarID__(self) -> int:  #26 (line in Coconut source)
        return self.number  #26 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #26 (line in Coconut source)

class IntBindingState(_coconut.NamedTuple("IntBindingState", [("nextFreeVar", 'int'), ("tree", 'T.Any')])):  #29 (line in Coconut source)
    """
    data IntBindingState t
      = IntBindingState {nextFreeVar :: Int, varBindings :: IntMap (UTerm t IntVar)}
    """  #33 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('nextFreeVar', 'tree')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        nextFreeVar: int  #29 (line in Coconut source)
        tree: T.Any  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nextFreeVar, tree,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    @property  #35 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def varBindings(self) -> T.Mapping[int, Term[IntVar]]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)(  #36 (line in Coconut source)
            inttree.items(self.tree))  #37 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __showsPrec__(self, _) -> _coconut.typing.Callable[[str], str]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(showString)(  #41 (line in Coconut source)
            f"IntBindingState {{ nextFreeVar = {self.nextFreeVar}, "  #42 (line in Coconut source)
            + f"varBindings = {show(self.varBindings)}}}")  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nextFreeVar', 'tree'))  #41 (line in Coconut source)

_empty = IntBindingState(0, None)  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _maybe(term: _coconut.typing.Optional[Term[IntVar]]) -> Maybe[Term[IntVar]]:  #50 (line in Coconut source)
    if term is None:  #51 (line in Coconut source)
        return nothing  #51 (line in Coconut source)
    return _coconut_tail_call_of(Just)(term)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #50 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields_IntBindingT(_coconut.typing.Tuple['StateT[IntBindingState, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #55 (line in Coconut source)
        __match_args__ = ('unIBT',)  #55 (line in Coconut source)
        def __new__(cls, unIBT: 'StateT[IntBindingState, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #55 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def unIBT(self) -> 'StateT[IntBindingState, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields_IntBindingT(_coconut.NamedTuple("IntBindingT", [("unIBT", 'StateT[IntBindingState, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class IntBindingT(_coconut_data_fields_IntBindingT[_coconut_typevar_M_0, _coconut_typevar_A_0], TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #55 (line in Coconut source)
    """
    newtype IntBindingT t m a -- a transformer that's a BindingMonad
    """  #58 (line in Coconut source)

    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('unIBT',)  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        unIBT: StateT[IntBindingState, _coconut_typevar_M_0, _coconut_typevar_A_0]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unIBT,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #55 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #55 (line in Coconut source)
        __iter_getitem__ = None  #55 (line in Coconut source)

    @staticmethod  #60 (line in Coconut source)
    def __lookupVar__(var: IntVar) -> IntBindingT[T.Any, Maybe[Term[IntVar]]]:  #61 (line in Coconut source)
        return IntBindingT(StateT(lambda s: pure((_maybe(inttree.lookup(var.number, s.tree)), s))))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __freeVar__() -> IntBindingT[T.Any, IntVar]:  #65 (line in Coconut source)
        return IntBindingT(  #66 (line in Coconut source)
            StateT(  #67 (line in Coconut source)
                lambda s: pure(  #68 (line in Coconut source)
                    (IntVar(s.nextFreeVar), s._replace(nextFreeVar=s.nextFreeVar + 1)))))  #69 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __bindVar__(var: IntVar, term: Term[IntVar]) -> IntBindingT[T.Any, Unit]:  #75 (line in Coconut source)
        return IntBindingT(  #76 (line in Coconut source)
            StateT(  #77 (line in Coconut source)
                lambda s: pure(  #78 (line in Coconut source)
                    ((), s._replace(tree=inttree.insert(var.number, term, s.tree))))))  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unIBT',))  #76 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def runIntBindingT(m: IntBindingT[T.Any, T.Any]) -> T.Any:  #85 (line in Coconut source)
    """
    runIntBindingT :: IntBindingT t m a -> m (a, IntBindingState t)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(runStateT)(IntBindingT.resolve(m).unIBT, _empty)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIntBindingT)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def evalIntBindingT(m: IntBindingT[T.Any, T.Any]) -> T.Any:  #92 (line in Coconut source)
    """
    evalIntBindingT :: Monad m => IntBindingT t m a -> m a
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(evalStateT)(IntBindingT.resolve(m).unIBT, _empty)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalIntBindingT)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def execIntBindingT(m: IntBindingT[T.Any, T.Any]) -> T.Any:  #99 (line in Coconut source)
    """
    execIntBindingT :: Monad m => IntBindingT t m a -> m (IntBindingState t)
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(execStateT)(IntBindingT.resolve(m).unIBT, _empty)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execIntBindingT)  #99 (line in Coconut source)


__all__ = [  #106 (line in Coconut source)
    "IntVar", "IntBindingState", "IntBindingT", "runIntBindingT", "evalIntBindingT",  #107 (line in Coconut source)
    "execIntBindingT"]  #108 (line in Coconut source)
