#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x390e7e4c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/OpenApi/Declare.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OpenApi.Declare: a monad for things that need some definitions, such as a
schema that refers to others. It's State, whose state is what's been declared so
far.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #10 (line in Coconut source)
from prelude.Control.Monad.State import gets  #10 (line in Coconut source)
from prelude.Control.Monad.State import modify  #10 (line in Coconut source)
from prelude.Control.Monad.State import runState  #10 (line in Coconut source)
from prelude.Control.Monad.State import State  #10 (line in Coconut source)

#: newtype DeclareT d m a = DeclareT {runDeclareT :: d -> m (d, a)}
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    Declare = _coconut.TypeAliasType("Declare", 'State[T.Any, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    Declare = _coconut_type_alias('Declare', 'State[T.Any, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #13 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    _Definitions = _coconut.TypeAliasType("_Definitions", 'T.Mapping[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _Definitions = _coconut_type_alias('_Definitions', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #14 (line in Coconut source)



class Note(_coconut.NamedTuple("Note", [("tp", 'T.Any')])):  #17 (line in Coconut source)
    """What a type is called, among what's been declared."""  #18 (line in Coconut source)


    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('tp',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        tp: T.Any  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp',))  #17 (line in Coconut source)

@_coconut_tco  #21 (line in Coconut source)
def declare(definitions: _Definitions) -> Declare[Unit]:  #21 (line in Coconut source)
    """
    declare :: MonadDeclare d m => d -> m ()
    -- unless there are already some with the same names
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(modify)(  #26 (line in Coconut source)
        lambda known: frozendict(  #27 (line in Coconut source)
            {**known, **{key: x for key, x in definitions.items() if key not in known}}))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(declare)  #21 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def look() -> Declare[_Definitions]:  #33 (line in Coconut source)
    """
    look :: MonadDeclare d m => m d
    -- what's been declared
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(looks)(ident)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(look)  #33 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def looks(func: _coconut.typing.Callable[[_Definitions], _coconut_typevar_A_1]) -> Declare[_coconut_typevar_A_1]:  #41 (line in Coconut source)
    """
    looks :: MonadDeclare d m => (d -> a) -> m a
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(gets)(func)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks)  #41 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #48 (line in Coconut source)

def runDeclare(  #48 (line in Coconut source)
    m: Declare[_coconut_typevar_A_2],  #49 (line in Coconut source)
    known: _Definitions=frozendict()) -> (  #50 (line in Coconut source)
    _coconut.typing.Tuple[_Definitions, _coconut_typevar_A_2]):  #51 (line in Coconut source)
    """
    runDeclare :: Declare d a -> d -> (d, a)
    -- the definitions that weren't known before, and the result
    """  #55 (line in Coconut source)
    _coconut_where_result_0, _coconut_where_end_0 = runState(m, known)  #66 (line in Coconut source)


    return (  #56 (line in Coconut source)
        frozendict({  #57 (line in Coconut source)
                key: x  #59 (line in Coconut source)
                for key, x in _coconut_where_end_0.items()  #60 (line in Coconut source)
                if key not in known and not (isinstance)(key, Note)}), _coconut_where_result_0)  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runDeclare)  #48 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def evalDeclare(m: Declare[_coconut_typevar_A_3], known: _Definitions=frozendict()) -> _coconut_typevar_A_3:  #69 (line in Coconut source)
    """
    evalDeclare :: Declare d a -> d -> a
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(m, known)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalDeclare)  #69 (line in Coconut source)


def execDeclare(m: Declare[T.Any], known: _Definitions=frozendict()) -> _Definitions:  #76 (line in Coconut source)
    """
    execDeclare :: Declare d a -> d -> d
    """  #79 (line in Coconut source)
    return runDeclare(m, known)[0]  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execDeclare)  #76 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def undeclare(m: Declare[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #83 (line in Coconut source)
    """
    undeclare :: Monoid d => Declare d a -> a
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(evalDeclare)(m)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(undeclare)  #83 (line in Coconut source)


__all__ = [  #90 (line in Coconut source)
    "Declare",  #91 (line in Coconut source)
    "declare",  #92 (line in Coconut source)
    "look",  #93 (line in Coconut source)
    "looks",  #94 (line in Coconut source)
    "runDeclare",  #95 (line in Coconut source)
    "evalDeclare",  #96 (line in Coconut source)
    "execDeclare",  #97 (line in Coconut source)
    "undeclare"]  #98 (line in Coconut source)
