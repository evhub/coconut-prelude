#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b0074e4

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Polysemy/Scoped.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Scoped (from the polysemy package): effects that are interpreted anew
for each part of a program that's inside of a scoped, such as one that needs a
resource of its own there. The arguments are the effect, functions from the
scope's parameter, and a program.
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Key  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Union  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Weaving  #11 (line in Coconut source)
from prelude.Polysemy.Internal import asSem  #11 (line in Coconut source)
from prelude.Polysemy.Internal import fill  #11 (line in Coconut source)
from prelude.Polysemy.Internal import forward  #11 (line in Coconut source)
from prelude.Polysemy.Internal import interpretH  #11 (line in Coconut source)
from prelude.Polysemy.Internal import interpretWeaving  #11 (line in Coconut source)
from prelude.Polysemy.Internal import keyOf  #11 (line in Coconut source)
from prelude.Polysemy.Internal import liftT  #11 (line in Coconut source)
from prelude.Polysemy.Internal import raiseUnder  #11 (line in Coconut source)
from prelude.Polysemy.Internal import raise_  #11 (line in Coconut source)
from prelude.Polysemy.Internal import runT  #11 (line in Coconut source)
from prelude.Polysemy.Internal import send  #11 (line in Coconut source)
from prelude.Polysemy.Internal import transform  #11 (line in Coconut source)


#: what gives a scope its resource: a function of the parameter, and of what
#: to do with the resource
if TYPE_CHECKING:  #35 (line in Coconut source)
    WithResource = _coconut.TypeAliasType("WithResource", '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], Sem[T.Any]]], Action[T.Any]]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    WithResource = _coconut_type_alias('WithResource', '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], Sem[T.Any]]], Action[T.Any]]', _coconut.globals())  #35 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #38 (line in Coconut source)
class Scoped(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
    """
    data Scoped (param :: Type) (effect :: Effect) :: Effect where
      Run :: forall param effect m a. Word -> effect m a -> Scoped param effect m a
      InScope :: forall param effect m a. param -> (Word -> m a) -> Scoped param effect m a
    """  #43 (line in Coconut source)


class Run(_coconut.NamedTuple("Run", [("effect", 'Key'), ("depth", 'int'), ("operation", 'T.Any')]), Scoped[T.Any]):  #46 (line in Coconut source)
    """An operation of the scope that's so many scopes deep."""  #47 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('effect', 'depth', 'operation')  #46 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        effect: Key  #46 (line in Coconut source)
        depth: int  #46 (line in Coconut source)
        operation: T.Any  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (effect, depth, operation,) = _coconut.data_field_getters(3)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #46 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #46 (line in Coconut source)
        __iter_getitem__ = None  #46 (line in Coconut source)

    def __operation__(self) -> (_coconut.typing.Tuple[Key, T.Any]):  #49 (line in Coconut source)
        return (_scoped_key(self.effect), self)  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('effect', 'depth', 'operation'))  #49 (line in Coconut source)

class InScope(_coconut.NamedTuple("InScope", [("effect", 'Key'), ("param", 'T.Any'), ("main", '_coconut.typing.Callable[[int], Action[T.Any]]')]), Scoped[T.Any]):  #52 (line in Coconut source)
    """A new scope, given how deep it is."""  #53 (line in Coconut source)

    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('effect', 'param', 'main')  #52 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        effect: Key  #52 (line in Coconut source)
        param: T.Any  #52 (line in Coconut source)
        main: _coconut.typing.Callable[[int], Action[T.Any]]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (effect, param, main,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #52 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #52 (line in Coconut source)
        __iter_getitem__ = None  #52 (line in Coconut source)

    def __operation__(self) -> (_coconut.typing.Tuple[Key, T.Any]):  #55 (line in Coconut source)
        return (_scoped_key(self.effect), self)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('effect', 'param', 'main'))  #55 (line in Coconut source)

class _OuterRun(_coconut.NamedTuple("_OuterRun", [("depth", 'int'), ("operation", 'T.Any')])):  #58 (line in Coconut source)
    """An operation of a scope outside of the one that's being interpreted."""  #59 (line in Coconut source)


    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('depth', 'operation')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        depth: int  #58 (line in Coconut source)
        operation: T.Any  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (depth, operation,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('depth', 'operation'))  #58 (line in Coconut source)

def _scoped_key(effect: Key) -> Key:  #62 (line in Coconut source)
    return (Scoped, effect)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scoped_key)  #62 (line in Coconut source)


def _outer_key(effect: Key) -> Key:  #65 (line in Coconut source)
    return (_OuterRun, effect)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outer_key)  #65 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def scoped(effect: T.Any, param: T.Any, m: Action[_coconut_typevar_A_1]) -> Sem[_coconut_typevar_A_1]:  #68 (line in Coconut source)
    """
    scoped :: forall param effect r. Member (Scoped param effect) r => param -> InterpreterFor effect r
    -- m, with its own interpreter for an effect, made from param
    """  #72 (line in Coconut source)
    _coconut_where_key_0 = keyOf(effect)  #74 (line in Coconut source)


    return _coconut_tail_call_of(send)(InScope(_coconut_where_key_0, param, lambda depth: transform(_coconut_where_key_0, _coconut_partial(Run, _coconut_where_key_0, depth), m)))  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scoped)  #68 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def scoped_(effect: T.Any, m: Action[_coconut_typevar_A_2]) -> Sem[_coconut_typevar_A_2]:  #77 (line in Coconut source)
    """
    scoped_ :: forall effect r. Member (Scoped_ effect) r => InterpreterFor effect r
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(scoped)(effect, (), m)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scoped_)  #77 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def rescope(effect: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_3]) -> Sem[_coconut_typevar_A_3]:  #84 (line in Coconut source)
    """
    rescope :: forall param0 param1 effect r. Member (Scoped param1 effect) r => (param0 -> param1) -> InterpreterFor (Scoped param0 effect) r
    -- changes the parameters of m's scopes
    """  #88 (line in Coconut source)
    if TYPE_CHECKING:  #90 (line in Coconut source)
        @_coconut_tco  #90 (line in Coconut source)
        def _coconut_where_change_0(op: _coconut.typing.Union[Run, InScope]) -> _coconut.typing.Union[Run, InScope]:  #90 (line in Coconut source)

            if _coconut.isinstance(op, InScope):  #92 (line in Coconut source)
                key = op.effect  #92 (line in Coconut source)
                param = op.param  #92 (line in Coconut source)
                main = op.main  #92 (line in Coconut source)
                return InScope(key, func(param), main)  #92 (line in Coconut source)
            return op  #93 (line in Coconut source)


    else:  #90 (line in Coconut source)
        @_coconut_tco  #90 (line in Coconut source)
        @_coconut_match_params('0 op', {"op": '_coconut.typing.Union[Run, InScope]', "return": '_coconut.typing.Union[Run, InScope]'}, closure={"_coconut": lambda: _coconut, "Run": lambda: Run, "InScope": lambda: InScope})  #90 (line in Coconut source)
        def _coconut_where_change_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
            if not _coconut_match_check_0:  #92 (line in Coconut source)
                if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, InScope):  #92 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, InScope, 'InScope', 3)  #92 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #92 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_1[0]  #92 (line in Coconut source)
                            _coconut_match_set_name_param = _coconut_match_temp_1[1]  #92 (line in Coconut source)
                            _coconut_match_set_name_main = _coconut_match_temp_1[2]  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    key = _coconut_match_set_name_key  #92 (line in Coconut source)
                    param = _coconut_match_set_name_param  #92 (line in Coconut source)
                    main = _coconut_match_set_name_main  #92 (line in Coconut source)

                    return _coconut_tail_call_of(InScope)(key, func(param), main)  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #93 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_temp_2  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_0 = True  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    op = _coconut_match_set_name_op  #93 (line in Coconut source)

                    return op  #93 (line in Coconut source)



            if _coconut_match_check_0 is False:  #90 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def change', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




    return _coconut_tail_call_of(transform)(_scoped_key(keyOf(effect)), _coconut_where_change_0, m)  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rescope)  #84 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _operation_of(key: Key, op: T.Any, weaving: Weaving, inside: T.Any) -> Sem[T.Any]:  #96 (line in Coconut source)
    return _coconut_tail_call_of(forward)(Union(key, 0, weaving.hoist(inside)._replace(weaveEffect=op)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operation_of)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def runScopedNew(  #100 (line in Coconut source)
    effect: T.Any,  #101 (line in Coconut source)
    interpreter: _coconut.typing.Callable[[T.Any, Sem[T.Any]], Action[T.Any]],  #102 (line in Coconut source)
    m: Action[_coconut_typevar_A_4]  #103 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_4]:  #104 (line in Coconut source)
    """
    runScopedNew :: forall param effect r. (forall q. param -> InterpreterFor effect (Opaque q ': r)) -> InterpreterFor (Scoped param effect) r
    -- given an interpreter of the effect for a parameter. An operation of an
    --  outer scope goes past the inner ones' interpreters
    """  #109 (line in Coconut source)
    _coconut_where_key_1 = keyOf(effect)  #111 (line in Coconut source)
    _coconut_where_this_0 = _scoped_key(_coconut_where_key_1)  #112 (line in Coconut source)
    _coconut_where_outer_0 = _outer_key(_coconut_where_key_1)  #113 (line in Coconut source)

    # Haskell's go: the scopes inside of one that's this deep
    @_coconut_tco  #116 (line in Coconut source)
    def _coconut_where_scopes_0(depth: int, m: Action[T.Any]) -> Sem[T.Any]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(interpretWeaving)(_coconut_where_this_0, _coconut_partial(_coconut_where_in_scope_0, depth), m)  #117 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_scopes_0, None, lambda: {"int": lambda: int, "Action": lambda: Action, "T": lambda: T, "Sem": lambda: Sem})  #116 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def _coconut_where_in_scope_0(depth: int, weaving: Weaving) -> Sem[T.Any]:  #119 (line in Coconut source)
        operation: _coconut.typing.Union[Run, InScope] = weaving.weaveEffect  #120 (line in Coconut source)
        _coconut_case_match_to_0 = operation  #121 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #122 (line in Coconut source)
            _coconut_match_set_name_run_depth = _coconut.unmatched  #122 (line in Coconut source)
            _coconut_match_set_name_op = _coconut.unmatched  #122 (line in Coconut source)
            run_depth = _coconut.unmatched  #122 (line in Coconut source)
            op = _coconut.unmatched  #122 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Run):  #122 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Run, 'Run', 3)  #122 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #122 (line in Coconut source)
                _coconut_match_set_name_run_depth = _coconut_match_temp_3[1]  #122 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_3[2]  #122 (line in Coconut source)
                _coconut_case_match_check_0 = True  #122 (line in Coconut source)
        if _coconut_case_match_check_0:  #122 (line in Coconut source)
            run_depth = _coconut_match_set_name_run_depth  #122 (line in Coconut source)
            op = _coconut_match_set_name_op  #122 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #122 (line in Coconut source)
            if run_depth == depth:  #125 (line in Coconut source)
                return _coconut_tail_call_of(_operation_of)(_coconut_where_key_1, op, weaving, _coconut_partial(_coconut_where_scopes_0, depth))  #124 (line in Coconut source)
            return _coconut_tail_call_of(_operation_of)(_coconut_where_outer_0, _OuterRun(run_depth, op), weaving, _coconut_partial(_coconut_where_scopes_0, depth))  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
                _coconut_match_set_name_param = _coconut.unmatched  #130 (line in Coconut source)
                _coconut_match_set_name_main = _coconut.unmatched  #130 (line in Coconut source)
                param = _coconut.unmatched  #130 (line in Coconut source)
                main = _coconut.unmatched  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, InScope):  #130 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, InScope, 'InScope', 3)  #130 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #130 (line in Coconut source)
                    _coconut_match_set_name_param = _coconut_match_temp_4[1]  #130 (line in Coconut source)
                    _coconut_match_set_name_main = _coconut_match_temp_4[2]  #130 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                param = _coconut_match_set_name_param  #130 (line in Coconut source)
                main = _coconut_match_set_name_main  #130 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
                return _coconut_tail_call_of(((_coconut_where_outer_runs_0)(  #131 (line in Coconut source)
                    depth,  #133 (line in Coconut source)
                    (raiseUnder)(_coconut_where_outer_0, [_coconut_where_key_1, _coconut_where_outer_0],  #135 (line in Coconut source)
                    (interpreter)(param, (_coconut_where_scopes_0)(  #134 (line in Coconut source)
                    depth + 1,  #136 (line in Coconut source)
                    _main(weaving, main(depth + 1)))))))  #132 (line in Coconut source)
                    .__fmap__)(weaving.weaveResult)  #137 (line in Coconut source)

        # Haskell's go': an inner scope's operations that are for this one
        if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Run) or _coconut.isinstance(_coconut_case_match_to_0, InScope):  #121 (line in Coconut source)
                    _coconut.match_already_handled()  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #121 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #121 (line in Coconut source)
                assert not _coconut.isinstance(operation, (Run, InScope))  #121 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_in_scope_0, None, lambda: {"int": lambda: int, "Weaving": lambda: Weaving, "Sem": lambda: Sem, "T": lambda: T})  #119 (line in Coconut source)


    @_coconut_tco  #141 (line in Coconut source)
    def _coconut_where_outer_runs_0(depth: int, m: Action[T.Any]) -> Sem[T.Any]:  #141 (line in Coconut source)
        return _coconut_tail_call_of(interpretWeaving)(_coconut_where_outer_0, lambda weaving: (  #142 (line in Coconut source)
            _operation_of(  #143 (line in Coconut source)
                _coconut_where_key_1, weaving.weaveEffect.operation, weaving, _coconut_partial(_coconut_where_outer_runs_0, depth))  #144 (line in Coconut source)
            if weaving.weaveEffect.depth == depth  #146 (line in Coconut source)
            else _operation_of(  #147 (line in Coconut source)
                _coconut_where_outer_0, weaving.weaveEffect, weaving, _coconut_partial(_coconut_where_outer_runs_0, depth)))  #148 (line in Coconut source)
            , m)  #150 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_outer_runs_0, None, lambda: {"int": lambda: int, "Action": lambda: Action, "T": lambda: T, "Sem": lambda: Sem})  #141 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def _coconut_where_start_0(weaving: Weaving) -> Sem[T.Any]:  #152 (line in Coconut source)
        operation: _coconut.typing.Union[Run, InScope] = weaving.weaveEffect  #153 (line in Coconut source)
        _coconut_case_match_to_1 = operation  #154 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #155 (line in Coconut source)
            _coconut_match_set_name_depth = _coconut.unmatched  #155 (line in Coconut source)
            depth = _coconut.unmatched  #155 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Run):  #155 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_1, Run, 'Run', 3)  #155 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #155 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_temp_5[1]  #155 (line in Coconut source)
                _coconut_case_match_check_1 = True  #155 (line in Coconut source)
        if _coconut_case_match_check_1:  #155 (line in Coconut source)
            depth = _coconut_match_set_name_depth  #155 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #155 (line in Coconut source)
            return _coconut_tail_call_of(error)(  #156 (line in Coconut source)
                f"runScopedNew: an operation at depth {depth}, outside of any scope")  #157 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #159 (line in Coconut source)
                _coconut_match_set_name_param = _coconut.unmatched  #159 (line in Coconut source)
                _coconut_match_set_name_main = _coconut.unmatched  #159 (line in Coconut source)
                param = _coconut.unmatched  #159 (line in Coconut source)
                main = _coconut.unmatched  #159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, InScope):  #159 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_1, InScope, 'InScope', 3)  #159 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #159 (line in Coconut source)
                    _coconut_match_set_name_param = _coconut_match_temp_6[1]  #159 (line in Coconut source)
                    _coconut_match_set_name_main = _coconut_match_temp_6[2]  #159 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_case_match_check_1:  #159 (line in Coconut source)
                param = _coconut_match_set_name_param  #159 (line in Coconut source)
                main = _coconut_match_set_name_main  #159 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #159 (line in Coconut source)
                return _coconut_tail_call_of(((interpretWeaving)(_coconut_where_outer_0, _unhandled_outer,  #160 (line in Coconut source)
                    (interpreter)(param, (_coconut_where_scopes_0)(0,  #164 (line in Coconut source)
                    (raiseUnder)(_coconut_where_this_0, [_coconut_where_key_1, _coconut_where_outer_0],  #162 (line in Coconut source)
                    _main(weaving, main(0)))))))  #161 (line in Coconut source)
                    .__fmap__)(weaving.weaveResult)  #166 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Run) or _coconut.isinstance(_coconut_case_match_to_1, InScope):  #154 (line in Coconut source)
                    _coconut.match_already_handled()  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #154 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #154 (line in Coconut source)
                assert not _coconut.isinstance(operation, (Run, InScope))  #154 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_start_0, None, lambda: {"Weaving": lambda: Weaving, "Sem": lambda: Sem, "T": lambda: T})  #152 (line in Coconut source)


    return _coconut_tail_call_of(interpretWeaving)(_coconut_where_this_0, _coconut_where_start_0, m)  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runScopedNew)  #100 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _main(weaving: Weaving, m: Action[T.Any]) -> Sem[T.Any]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(weaving.weaveDistrib)(fill(weaving.weaveState, m))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_main)  #170 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _unhandled_outer(weaving: Weaving) -> T.NoReturn:  #174 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"runScopedNew: unhandled operation at depth {weaving.weaveEffect.depth}")  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unhandled_outer)  #174 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def interpretScopedH(  #178 (line in Coconut source)
    effect: T.Any,  #179 (line in Coconut source)
    withResource: WithResource,  #180 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any, T.Any], Action[T.Any]],  #181 (line in Coconut source)
    m: Action[_coconut_typevar_A_5]  #182 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_5]:  #183 (line in Coconut source)
    """
    interpretScopedH :: forall resource param effect r. (forall q x. param -> (resource -> Sem (Opaque q ': r) x) -> Sem (Opaque q ': r) x) -> (forall q r0 x. resource -> effect (Sem r0) x -> Tactical effect (Sem r0) (Opaque q ': r) x) -> InterpreterFor (Scoped param effect) r
    -- given how to get a scope's resource, and what to do for an operation
    --  with it, as for interpretH
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(runScopedNew)(effect, lambda param, inner: withResource(  #189 (line in Coconut source)
        param, lambda resource: interpretH(effect, _coconut_partial(handler, resource), inner))  #190 (line in Coconut source)
        , m)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretScopedH)  #178 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def interpretScopedH_(  #194 (line in Coconut source)
    effect: T.Any,  #195 (line in Coconut source)
    withResource: WithResource,  #196 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any, T.Any], Action[T.Any]],  #197 (line in Coconut source)
    m: Action[_coconut_typevar_A_6]  #198 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_6]:  #199 (line in Coconut source)
    """
    interpretScopedH' :: forall resource param effect r. (forall e r0 x. param -> (resource -> Tactical e (Sem r0) r x) -> Tactical e (Sem r0) r x) -> (forall r0 x. resource -> effect (Sem r0) x -> Tactical (Scoped param effect) (Sem r0) r x) -> InterpreterFor (Scoped param effect) r
    -- like interpretScopedH, but with functions that are themselves handlers
    --  of the Scoped effect
    """  #204 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _coconut_where_go_0(resources: _coconut.typing.Sequence[T.Any], m: Action[T.Any]) -> Sem[T.Any]:  #206 (line in Coconut source)
        return _coconut_tail_call_of(interpretH)(_scoped_key(keyOf(effect)), _coconut_partial(_coconut_where_handle_0, resources), m)  #207 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Action": lambda: Action, "Sem": lambda: Sem})  #206 (line in Coconut source)


    if TYPE_CHECKING:  #209 (line in Coconut source)
        @_coconut_tco  #209 (line in Coconut source)
        def _coconut_where_handle_0(resources: _coconut.typing.Sequence[T.Any], op: _coconut.typing.Union[Run, InScope]) -> Action[T.Any]:  #209 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #209 (line in Coconut source)
                if _coconut.isinstance(op, Run) or _coconut.isinstance(op, InScope):  #209 (line in Coconut source)
                    pass  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #209 (line in Coconut source)
            if _coconut.isinstance(op, Run):  #211 (line in Coconut source)
                depth = op.depth  #211 (line in Coconut source)
                _coconut_case_op_0 = op.operation  #211 (line in Coconut source)
                return handler(resources[depth], _coconut_case_op_0)  #211 (line in Coconut source)
            if _coconut.isinstance(op, InScope):  #212 (line in Coconut source)
                param = op.param  #212 (line in Coconut source)
                main = op.main  #212 (line in Coconut source)
                return withResource(  #212 (line in Coconut source)
                    param,  #213 (line in Coconut source)
                    lambda resource: runT(main(len(resources))).__bind__(  #214 (line in Coconut source)
                        _coconut_partial(_coconut_where_go_0, [*resources, resource])))  #215 (line in Coconut source)


            raise _coconut.NotImplementedError  #209 (line in Coconut source)
    else:  #209 (line in Coconut source)
        @_coconut_tco  #209 (line in Coconut source)
        @_coconut_match_params('2 resources, op', {"resources": '_coconut.typing.Sequence[T.Any]', "op": '_coconut.typing.Union[Run, InScope]', "return": 'Action[T.Any]'}, closure={"_coconut": lambda: _coconut, "T": lambda: T, "Run": lambda: Run, "InScope": lambda: InScope, "Action": lambda: Action})  #209 (line in Coconut source)
        def _coconut_where_handle_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #209 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
            if not _coconut_match_check_1:  #211 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("resources" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                    _coconut_match_set_name_resources = _coconut_match_args[0]  #211 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #211 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Run):  #211 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, Run, 'Run', 3)  #211 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #211 (line in Coconut source)
                            _coconut_match_set_name_depth = _coconut_match_temp_8[1]  #211 (line in Coconut source)
                            _coconut_match_set_name_op = _coconut_match_temp_8[2]  #211 (line in Coconut source)
                            if not _coconut_match_kwargs:  #211 (line in Coconut source)
                                _coconut_match_check_1 = True  #211 (line in Coconut source)
                if _coconut_match_check_1:  #211 (line in Coconut source)
                    resources = _coconut_match_set_name_resources  #211 (line in Coconut source)
                    depth = _coconut_match_set_name_depth  #211 (line in Coconut source)
                    op = _coconut_match_set_name_op  #211 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(resources[depth], op)  #211 (line in Coconut source)

            if not _coconut_match_check_1:  #212 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("resources" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                    _coconut_match_set_name_resources = _coconut_match_args[0]  #212 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #212 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, InScope):  #212 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, InScope, 'InScope', 3)  #212 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #212 (line in Coconut source)
                            _coconut_match_set_name_param = _coconut_match_temp_10[1]  #212 (line in Coconut source)
                            _coconut_match_set_name_main = _coconut_match_temp_10[2]  #212 (line in Coconut source)
                            if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                _coconut_match_check_1 = True  #212 (line in Coconut source)
                if _coconut_match_check_1:  #212 (line in Coconut source)
                    resources = _coconut_match_set_name_resources  #212 (line in Coconut source)
                    param = _coconut_match_set_name_param  #212 (line in Coconut source)
                    main = _coconut_match_set_name_main  #212 (line in Coconut source)

                    return _coconut_tail_call_of(withResource)(param,  #212 (line in Coconut source)
                        lambda resource: runT(main(len(resources))).__bind__(  #214 (line in Coconut source)
                            _coconut_partial(_coconut_where_go_0, [*resources, resource])))  #215 (line in Coconut source)



            if _coconut_match_check_1 is False:  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handle', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)




    return _coconut_tail_call_of(_coconut_where_go_0)([], m)  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretScopedH_)  #194 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def interpretScoped(  #220 (line in Coconut source)
    effect: T.Any,  #221 (line in Coconut source)
    withResource: WithResource,  #222 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any, T.Any], Action[T.Any]],  #223 (line in Coconut source)
    m: Action[_coconut_typevar_A_7]  #224 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_7]:  #225 (line in Coconut source)
    """
    interpretScoped :: forall resource param effect r. (forall q x. param -> (resource -> Sem (Opaque q ': r) x) -> Sem (Opaque q ': r) x) -> (forall m x. resource -> effect m x -> Sem r x) -> InterpreterFor (Scoped param effect) r
    -- for operations with no actions inside them, as interpret is
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(interpretScopedWith)(effect, [], withResource, handler, m)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretScoped)  #220 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def interpretScopedAs(  #233 (line in Coconut source)
    effect: T.Any,  #234 (line in Coconut source)
    resource: _coconut.typing.Callable[[T.Any], Action[T.Any]],  #235 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any, T.Any], Action[T.Any]],  #236 (line in Coconut source)
    m: Action[_coconut_typevar_A_8]  #237 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_8]:  #238 (line in Coconut source)
    """
    interpretScopedAs :: forall resource param effect r. (param -> Sem r resource) -> (forall m x. resource -> effect m x -> Sem r x) -> InterpreterFor (Scoped param effect) r
    -- for a resource that doesn't have to be released
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(interpretScoped)(effect, _acquiring(effect, resource), handler, m)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretScopedAs)  #233 (line in Coconut source)


def _acquiring(effect: T.Any, resource: _coconut.typing.Callable[[T.Any], Action[T.Any]]) -> WithResource:  #246 (line in Coconut source)
    return lambda param, use: raise_(_outer_key(keyOf(effect)), resource(param)).__bind__(use)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acquiring)  #246 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def interpretScopedWithH(  #250 (line in Coconut source)
    effect: T.Any,  #251 (line in Coconut source)
    extra: _coconut.typing.Sequence[T.Any],  #252 (line in Coconut source)
    withResource: WithResource,  #253 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any, T.Any], Action[T.Any]],  #254 (line in Coconut source)
    m: Action[_coconut_typevar_A_9]  #255 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_9]:  #256 (line in Coconut source)
    """
    interpretScopedWithH :: forall extra resource param effect r. KnownList extra => (forall q x. param -> (resource -> Sem (Append extra (Opaque q ': r)) x) -> Sem (Opaque q ': r) x) -> (forall q r0 x. resource -> effect (Sem r0) x -> Tactical effect (Sem r0) (Append extra (Opaque q ': r)) x) -> InterpreterFor (Scoped param effect) r
    -- like interpretScopedH, but the handler can use a list of extra effects,
    --  which withResource has to interpret
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(runScopedNew)(effect, lambda param, inner: withResource(param, lambda resource: interpretH(  #262 (line in Coconut source)
        effect,  #263 (line in Coconut source)
        _coconut_partial(handler, resource),  #264 (line in Coconut source)
        raiseUnder(effect, extra, inner)))  #265 (line in Coconut source)
        , m)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretScopedWithH)  #250 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def interpretScopedWith(  #269 (line in Coconut source)
    effect: T.Any,  #270 (line in Coconut source)
    extra: _coconut.typing.Sequence[T.Any],  #271 (line in Coconut source)
    withResource: WithResource,  #272 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any, T.Any], Action[T.Any]],  #273 (line in Coconut source)
    m: Action[_coconut_typevar_A_10]  #274 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_10]:  #275 (line in Coconut source)
    """
    interpretScopedWith :: forall extra param resource effect r. KnownList extra => (forall q x. param -> (resource -> Sem (Append extra (Opaque q ': r)) x) -> Sem (Opaque q ': r) x) -> (forall m x. resource -> effect m x -> Sem (Append extra r) x) -> InterpreterFor (Scoped param effect) r
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(interpretScopedWithH)(effect, extra, withResource, lambda resource, op: liftT(  #279 (line in Coconut source)
        raise_(_outer_key(keyOf(effect)), asSem(handler(resource, op))))  #280 (line in Coconut source)
        , m)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretScopedWith)  #269 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def interpretScopedWith_(  #284 (line in Coconut source)
    effect: T.Any,  #285 (line in Coconut source)
    extra: _coconut.typing.Sequence[T.Any],  #286 (line in Coconut source)
    withResource: _coconut.typing.Callable[[T.Any, Sem[T.Any]], Action[T.Any]],  #287 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], Action[T.Any]],  #288 (line in Coconut source)
    m: Action[_coconut_typevar_A_11]  #289 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_11]:  #290 (line in Coconut source)
    """
    interpretScopedWith_ :: forall extra param effect r. KnownList extra => (forall q x. param -> Sem (Append extra (Opaque q ': r)) x -> Sem (Opaque q ': r) x) -> (forall m x. effect m x -> Sem (Append extra r) x) -> InterpreterFor (Scoped param effect) r
    -- for when the extra effects are all that there is to a scope
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(interpretScopedWith)(  #295 (line in Coconut source)
        effect,  #296 (line in Coconut source)
        extra,  #297 (line in Coconut source)
        lambda param, use: withResource(param, use(())),  #298 (line in Coconut source)
        lambda _, op: handler(op),  #299 (line in Coconut source)
        m)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretScopedWith_)  #284 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def runScoped(  #304 (line in Coconut source)
    effect: T.Any,  #305 (line in Coconut source)
    withResource: WithResource,  #306 (line in Coconut source)
    interpreter: _coconut.typing.Callable[[T.Any, Sem[T.Any]], Action[T.Any]],  #307 (line in Coconut source)
    m: Action[_coconut_typevar_A_12]  #308 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_12]:  #309 (line in Coconut source)
    """
    runScoped :: forall resource param effect r. (forall q x. param -> (resource -> Sem (Opaque q ': r) x) -> Sem (Opaque q ': r) x) -> (forall q. resource -> InterpreterFor effect (Opaque q ': r)) -> InterpreterFor (Scoped param effect) r
    -- given an interpreter for the effect rather than a handler
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(runScopedNew)(effect, lambda param, inner: withResource(  #314 (line in Coconut source)
        param, lambda resource: asSem(interpreter(resource, inner)))  #315 (line in Coconut source)
        , m)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runScoped)  #304 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def runScopedAs(  #319 (line in Coconut source)
    effect: T.Any,  #320 (line in Coconut source)
    resource: _coconut.typing.Callable[[T.Any], Action[T.Any]],  #321 (line in Coconut source)
    interpreter: _coconut.typing.Callable[[T.Any, Sem[T.Any]], Action[T.Any]],  #322 (line in Coconut source)
    m: Action[_coconut_typevar_A_13]  #323 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_13]:  #324 (line in Coconut source)
    """
    runScopedAs :: forall resource param effect r. (param -> Sem r resource) -> (forall q. resource -> InterpreterFor effect (Opaque q ': r)) -> InterpreterFor (Scoped param effect) r
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(runScoped)(effect, _acquiring(effect, resource), interpreter, m)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runScopedAs)  #319 (line in Coconut source)


__all__ = [  #331 (line in Coconut source)
    "WithResource",  #332 (line in Coconut source)
    "Scoped",  #333 (line in Coconut source)
    "Run",  #334 (line in Coconut source)
    "InScope",  #335 (line in Coconut source)
    "scoped",  #336 (line in Coconut source)
    "scoped_",  #337 (line in Coconut source)
    "rescope",  #338 (line in Coconut source)
    "runScopedNew",  #339 (line in Coconut source)
    "interpretScopedH",  #340 (line in Coconut source)
    "interpretScopedH_",  #341 (line in Coconut source)
    "interpretScoped",  #342 (line in Coconut source)
    "interpretScopedAs",  #343 (line in Coconut source)
    "interpretScopedWithH",  #344 (line in Coconut source)
    "interpretScopedWith",  #345 (line in Coconut source)
    "interpretScopedWith_",  #346 (line in Coconut source)
    "runScoped",  #347 (line in Coconut source)
    "runScopedAs"]  #348 (line in Coconut source)
