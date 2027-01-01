#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89cb9135

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Ersatz/Bit.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Bit: bools that a solver will find, and formulas of them.

A Bit isn't true or false yet, so it can't be used in an if, or with and, or,
and not. Write x & y, x | y, ~x, and x ^ y, or Haskell's operators:

    from prelude.Ersatz import assert_, operator &&, operator ||, operator ==>
    assert_((x && y) ==> (y || z))

(all of Haskell's operators have the same precedence in Coconut, so they need
parentheses). The functions here (not_, and_, or_, all, any, xor, choose, …)
also work on Python's bools, and on tuples and data types whose fields they
work on, one field at a time. A class of yours is a Boolean if it defines
__and__, __or__, __xor__, and __invert__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
from builtins import all as _every  #18 (line in Coconut source)
from builtins import any as _some  #18 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #20 (line in Coconut source)
from prelude.base.show import showParen  #21 (line in Coconut source)
from prelude.base.show import showsPrec  #21 (line in Coconut source)
from prelude.base.show import showString  #21 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Control.Monad.State import runState  #23 (line in Coconut source)
from prelude.Control.Monad.State import State  #23 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import Formula  #24 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaAnd  #24 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaLiteral  #24 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaMux  #24 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaXor  #24 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import Literal  #27 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import literalFalse  #27 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import literalTrue  #27 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import negateLiteral  #27 (line in Coconut source)
from prelude.Ersatz.Problem import namedLiteral  #33 (line in Coconut source)
from prelude.Ersatz.Problem import nameLiteral  #33 (line in Coconut source)
from prelude.Ersatz.Problem import newLiteral  #33 (line in Coconut source)
from prelude.Ersatz.Problem import SAT  #33 (line in Coconut source)
from prelude.Ersatz.Problem import withSAT  #33 (line in Coconut source)




class _coconut_union_Bit(_coconut.union_base):  #41 (line in Coconut source)
    """
    data Bit
      = And (Seq Bit)
      | Xor Bit Bit
      | Mux Bit Bit Bit
      | Not Bit
      | Var Literal
      | Run (forall m s. MonadSAT s m => m Bit)
    """  #50 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[And], _coconut.typing.Type[Xor], _coconut.typing.Type[Mux], _coconut.typing.Type[Not], _coconut.typing.Type[Var], _coconut.typing.Type[Run]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Bit]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('And', 'Xor', 'Mux', 'Not', 'Var', 'Run')  #41 (line in Coconut source)

    @_coconut_tco  #59 (line in Coconut source)
    def __and__(self: Bit, other: _coconut.typing.Union[Bit, bool]) -> Bit:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
        return _coconut_tail_call_of(_and)(self, asBit(other))  #59 (line in Coconut source)

    @_coconut_tco  #60 (line in Coconut source)
    def __rand__(self: Bit, other: bool) -> Bit:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return _coconut_tail_call_of(_and)(asBit(other), self)  #60 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def __or__(self: Bit, other: _coconut.typing.Union[Bit, bool]) -> Bit:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
        return _coconut_tail_call_of(_or)(self, asBit(other))  #61 (line in Coconut source)

    @_coconut_tco  #62 (line in Coconut source)
    def __ror__(self: Bit, other: bool) -> Bit:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        return _coconut_tail_call_of(_or)(asBit(other), self)  #62 (line in Coconut source)

    @_coconut_tco  #63 (line in Coconut source)
    def __xor__(self: Bit, other: _coconut.typing.Union[Bit, bool]) -> Bit:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return _coconut_tail_call_of(_xor)(self, asBit(other))  #63 (line in Coconut source)

    @_coconut_tco  #64 (line in Coconut source)
    def __rxor__(self: Bit, other: bool) -> Bit:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
        return _coconut_tail_call_of(_xor)(asBit(other), self)  #64 (line in Coconut source)

    @_coconut_tco  #65 (line in Coconut source)
    def __invert__(self: Bit) -> Bit:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)
        return _coconut_tail_call_of(_not)(self)  #65 (line in Coconut source)


    def __bool__(self: Bit) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        raise TypeError(  #68 (line in Coconut source)
            "a Bit isn't true or false until its problem is solved: use &, |, and ~ rather than and, or, and not")  #69 (line in Coconut source)


    if TYPE_CHECKING:  #72 (line in Coconut source)
        @_coconut_tco  #72 (line in Coconut source)
        def __showsPrec__(self: Bit, d: int) -> _coconut.typing.Callable[[str], str]:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)

            if _coconut.isinstance(self, Run):  #74 (line in Coconut source)
                return showParen(d > 10, showString("Run ..."))  #74 (line in Coconut source)
            return showParen(  #75 (line in Coconut source)
                d > 10,  #76 (line in Coconut source)
                _coconut_base_compose(reduce(  #77 (line in Coconut source)
                    lambda shown, field: _coconut_base_compose(field, (showString(" "), 0, False), (shown, 0, False)), [  #78 (line in Coconut source)
                        showsPrec(11, list(x) if (_is_plain_tuple)(x) else x)  #80 (line in Coconut source)
                        for x in tuple(T.cast(T.Any, self))]),  #81 (line in Coconut source)
                (showString(type(self).__name__ + " "), 0, False)))  #77 (line in Coconut source)


    # true, false :: Bit
    else:  #72 (line in Coconut source)
        @_coconut_tco  #72 (line in Coconut source)
        @_coconut_match_params('0 self, d', {"d": 'int', "return": '_coconut.typing.Callable[[str], str]'}, classdict=_coconut.locals())  #72 (line in Coconut source)
        def __showsPrec__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #72 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #72 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #72 (line in Coconut source)
            if not _coconut_match_check_0:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #74 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Run):  #74 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Run and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Run, 'Run', 1)  #74 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_1  #74 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    d = _coconut_match_set_name_d  #74 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(d > 10, showString("Run ..."))  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #75 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #75 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_3  #75 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_4  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    self = _coconut_match_set_name_self  #75 (line in Coconut source)
                    d = _coconut_match_set_name_d  #75 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(  #75 (line in Coconut source)
                        d > 10,  #76 (line in Coconut source)
                        _coconut_base_compose(reduce(  #77 (line in Coconut source)
                            lambda shown, field: _coconut_base_compose(field, (showString(" "), 0, False), (shown, 0, False)), [  #78 (line in Coconut source)
                                showsPrec(11, list(x) if (_is_plain_tuple)(x) else x)  #80 (line in Coconut source)
                                for x in tuple(T.cast(T.Any, self))]),  #81 (line in Coconut source)
                        (showString(type(self).__name__ + " "), 0, False)))  #77 (line in Coconut source)




            if _coconut_match_check_0 is False:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __showsPrec__', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Bit = _coconut.class_named(_coconut_py_str('Bit'))(_coconut_union_Bit)  #41 (line in Coconut source)
class And(_coconut_union_Bit, _coconut.NamedTuple("And", [("bits", 'T.Tuple[Bit, ...]')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('bits',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        bits: T.Tuple[Bit, ...]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bits,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bits',))  #51 (line in Coconut source)
class Xor(_coconut_union_Bit, _coconut.NamedTuple("Xor", [("left", 'Bit'), ("right", 'Bit')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('left', 'right')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        left: Bit  #52 (line in Coconut source)
        right: Bit  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #52 (line in Coconut source)
class Mux(_coconut_union_Bit, _coconut.NamedTuple("Mux", [("ifFalse", 'Bit'), ("ifTrue", 'Bit'), ("selector", 'Bit')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('ifFalse', 'ifTrue', 'selector')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        ifFalse: Bit  #53 (line in Coconut source)
        ifTrue: Bit  #53 (line in Coconut source)
        selector: Bit  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ifFalse, ifTrue, selector,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ifFalse', 'ifTrue', 'selector'))  #53 (line in Coconut source)
class Not(_coconut_union_Bit, _coconut.NamedTuple("Not", [("bit", 'Bit')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('bit',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        bit: Bit  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bit,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bit',))  #54 (line in Coconut source)
class Var(_coconut_union_Bit, _coconut.NamedTuple("Var", [("literal", 'Literal')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('literal',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        literal: Literal  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (literal,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('literal',))  #55 (line in Coconut source)
class Run(_coconut_union_Bit, _coconut.NamedTuple("Run", [("action", 'State[T.Any, Bit]')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('action',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        action: State[T.Any, Bit]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #56 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    Bit: _coconut.typing.TypeAlias = And | Xor | Mux | Not | Var | Run  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_Bit.__union_variants__ = (And, Xor, Mux, Not, Var, Run)  #41 (line in Coconut source)
    _coconut_union_Bit.__union__ = _coconut_union_Bit  #41 (line in Coconut source)
    Bit = _coconut_union_Bit  #41 (line in Coconut source)

true: Bit = Var(literalTrue)  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
false: Bit = Var(literalFalse)  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


def bool_(x: bool) -> Bit:  #92 (line in Coconut source)
    """
    bool :: Bool -> Bit
    """  #95 (line in Coconut source)
    return true if x else false  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool_)  #92 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    def asBit(x: _coconut.typing.Union[Bit, bool]) -> Bit:  #99 (line in Coconut source)
        """A Bit from a bool, or one that already is one."""  #99 (line in Coconut source)

        if x is True:  #102 (line in Coconut source)
            return true  #102 (line in Coconut source)
        if x is False:  #103 (line in Coconut source)
            return false  #103 (line in Coconut source)
        return T.cast(Bit, x)  #104 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Bit, bool]', "return": 'Bit'})  #99 (line in Coconut source)
    def asBit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """A Bit from a bool, or one that already is one."""  #99 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
                if x is True:  #102 (line in Coconut source)

                    return true  #102 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut_match_check_1 = False  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                if x is False:  #103 (line in Coconut source)

                    return false  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_1 = False  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #104 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                x = _coconut_match_set_name_x  #104 (line in Coconut source)

                return T.cast(Bit, x)  #104 (line in Coconut source)



        if _coconut_match_check_1 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asBit', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




if TYPE_CHECKING:  #107 (line in Coconut source)
    def _and(x: Bit, y: Bit) -> Bit:  #107 (line in Coconut source)

        if _coconut.isinstance(x, Var) and _coconut.bool():  #109 (line in Coconut source)
            return false  #109 (line in Coconut source)
        if _coconut.isinstance(y, Var) and _coconut.bool():  #110 (line in Coconut source)
            return false  #110 (line in Coconut source)
        if _coconut.isinstance(y, Var) and _coconut.bool():  #111 (line in Coconut source)
            return x  #111 (line in Coconut source)
        if _coconut.isinstance(x, Var) and _coconut.bool():  #112 (line in Coconut source)
            return y  #112 (line in Coconut source)
        if _coconut.isinstance(x, And) and _coconut.isinstance(y, And):  #113 (line in Coconut source)
            _coconut_case_xs_0 = x.bits  #113 (line in Coconut source)
            _coconut_case_ys_0 = y.bits  #113 (line in Coconut source)
            return And((*_coconut_case_xs_0, *_coconut_case_ys_0))  #113 (line in Coconut source)
        if _coconut.isinstance(x, And):  #114 (line in Coconut source)
            _coconut_case_y_0 = _coconut_sentinel  #114 (line in Coconut source)
            _coconut_case_xs_1 = x.bits  #114 (line in Coconut source)
            return And((*_coconut_case_xs_1, _coconut_case_y_0))  #114 (line in Coconut source)
        if _coconut.isinstance(y, And):  #115 (line in Coconut source)
            _coconut_case_ys_1 = y.bits  #115 (line in Coconut source)
            return And((x, *_coconut_case_ys_1))  #115 (line in Coconut source)
        return And((x, y))  #116 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Bit', "y": 'Bit', "return": 'Bit'})  #107 (line in Coconut source)
    def _and(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
        if not _coconut_match_check_2:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Var):  #109 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Var and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Var, 'Var', 1)  #109 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[0] == literalFalse):  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)

                return false  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            if not TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Var)) if _coconut_match_args_len == 2 else False  #110 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #110 (line in Coconut source)
                if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #110 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, Var)):  #110 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Var and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Var, 'Var', 1)  #110 (line in Coconut source)
                        if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[0] == literalFalse):  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_2 = True  #110 (line in Coconut source)
                if _coconut_match_check_2:  #110 (line in Coconut source)

                    return false  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #111 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #111 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #111 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Var)):  #111 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Var and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Var, 'Var', 1)  #111 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == literalTrue):  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_2 = True  #111 (line in Coconut source)
                if _coconut_match_check_2:  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)

                    return x  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Var):  #112 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Var and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Var, 'Var', 1)  #112 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_15  #112 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == literalTrue):  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                y = _coconut_match_set_name_y  #112 (line in Coconut source)

                return y  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2:  #113 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #113 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_17, And)) and (_coconut.isinstance(_coconut_match_temp_18, And)):  #113 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is And and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, And, 'And', 1)  #113 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is And and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, And, 'And', 1)  #113 (line in Coconut source)
                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #113 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_19[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_20[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #113 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #113 (line in Coconut source)

                return And((*xs, *ys))  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, And):  #114 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is And and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, And, 'And', 1)  #114 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_22  #114 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_23[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_2 = True  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #114 (line in Coconut source)
                y = _coconut_match_set_name_y  #114 (line in Coconut source)

                return And((*xs, y))  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, And):  #115 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is And and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, And, 'And', 1)  #115 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_25[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #115 (line in Coconut source)

                return And((x, *ys))  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #116 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_27  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)
                y = _coconut_match_set_name_y  #116 (line in Coconut source)

                return And((x, y))  #116 (line in Coconut source)



        if _coconut_match_check_2 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _and', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




@_coconut_tco  #119 (line in Coconut source)
def _or(x: Bit, y: Bit) -> Bit:  #119 (line in Coconut source)
    return _coconut_tail_call_of(_not)(_and(_not(x), _not(y)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or)  #119 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    def _not(x: Bit) -> Bit:  #122 (line in Coconut source)

        if _coconut.isinstance(x, Not):  #124 (line in Coconut source)
            _coconut_case_x_0 = x.bit  #124 (line in Coconut source)
            return _coconut_case_x_0  #124 (line in Coconut source)
        if _coconut.isinstance(x, Var):  #125 (line in Coconut source)
            literal = x.literal  #125 (line in Coconut source)
            return Var(negateLiteral(literal))  #125 (line in Coconut source)
        return Not(x)  #126 (line in Coconut source)


else:  #122 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Bit', "return": 'Bit'})  #122 (line in Coconut source)
    def _not(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        if not _coconut_match_check_3:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Not):  #124 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Not and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Not, 'Not', 1)  #124 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)

                return x  #124 (line in Coconut source)

        if not _coconut_match_check_3:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Var):  #125 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Var and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, Var, 'Var', 1)  #125 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_literal = _coconut_match_temp_31[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_match_check_3:  #125 (line in Coconut source)
                literal = _coconut_match_set_name_literal  #125 (line in Coconut source)

                return Var(negateLiteral(literal))  #125 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)

                return Not(x)  #126 (line in Coconut source)



        if _coconut_match_check_3 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _not', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _xor(x: Bit, y: Bit) -> Bit:  #129 (line in Coconut source)

        if _coconut.isinstance(y, Var) and _coconut.bool():  #131 (line in Coconut source)
            return x  #131 (line in Coconut source)
        if _coconut.isinstance(x, Var) and _coconut.bool():  #132 (line in Coconut source)
            return y  #132 (line in Coconut source)
        if _coconut.isinstance(y, Var) and _coconut.bool():  #133 (line in Coconut source)
            return _not(x)  #133 (line in Coconut source)
        if _coconut.isinstance(x, Var) and _coconut.bool():  #134 (line in Coconut source)
            return _not(y)  #134 (line in Coconut source)
        if _coconut.isinstance(x, Not) and _coconut.isinstance(y, Not):  #135 (line in Coconut source)
            _coconut_case_x_1 = x.bit  #135 (line in Coconut source)
            _coconut_case_y_1 = y.bit  #135 (line in Coconut source)
            return Xor(_coconut_case_x_1, _coconut_case_y_1)  #135 (line in Coconut source)
        if _coconut.isinstance(y, Not):  #136 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #136 (line in Coconut source)
            _coconut_case_y_2 = y.bit  #136 (line in Coconut source)
            return Not(Xor(_coconut_case_x_2, _coconut_case_y_2))  #136 (line in Coconut source)
        if _coconut.isinstance(x, Not):  #137 (line in Coconut source)
            _coconut_case_x_3 = x.bit  #137 (line in Coconut source)
            return Not(Xor(_coconut_case_x_3, y))  #137 (line in Coconut source)
        return Xor(x, y)  #138 (line in Coconut source)


# Functions on any Boolean:


else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Bit', "y": 'Bit', "return": 'Bit'})  #129 (line in Coconut source)
    def _xor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_4:  #131 (line in Coconut source)
            if not TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], Var)) if _coconut_match_args_len == 2 else False  #131 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #131 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #131 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #131 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_33, Var)):  #131 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Var and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, Var, 'Var', 1)  #131 (line in Coconut source)
                        if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_34[0] == literalFalse):  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_4 = True  #131 (line in Coconut source)
                if _coconut_match_check_4:  #131 (line in Coconut source)
                    x = _coconut_match_set_name_x  #131 (line in Coconut source)

                    return x  #131 (line in Coconut source)

        if not _coconut_match_check_4:  #132 (line in Coconut source)
            if not TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Var)) if 1 <= _coconut_match_args_len <= 2 else False  #132 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #132 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #132 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #132 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, Var)):  #132 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Var and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, Var, 'Var', 1)  #132 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_36  #132 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_37[0] == literalFalse):  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_4 = True  #132 (line in Coconut source)
                if _coconut_match_check_4:  #132 (line in Coconut source)
                    y = _coconut_match_set_name_y  #132 (line in Coconut source)

                    return y  #132 (line in Coconut source)

        if not _coconut_match_check_4:  #133 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1]  #133 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, Var)):  #133 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Var and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, Var, 'Var', 1)  #133 (line in Coconut source)
                        if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_39[0] == literalTrue):  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_4 = True  #133 (line in Coconut source)
                if _coconut_match_check_4:  #133 (line in Coconut source)
                    x = _coconut_match_set_name_x  #133 (line in Coconut source)

                    return _coconut_tail_call_of(_not)(x)  #133 (line in Coconut source)

        if not _coconut_match_check_4:  #134 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #134 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #134 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_40, Var)):  #134 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Var and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Var, 'Var', 1)  #134 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_41  #134 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_42[0] == literalTrue):  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_4 = True  #134 (line in Coconut source)
                if _coconut_match_check_4:  #134 (line in Coconut source)
                    y = _coconut_match_set_name_y  #134 (line in Coconut source)

                    return _coconut_tail_call_of(_not)(y)  #134 (line in Coconut source)

        if not _coconut_match_check_4:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2:  #135 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #135 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_43, Not)) and (_coconut.isinstance(_coconut_match_temp_44, Not)):  #135 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Not and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Not, 'Not', 1)  #135 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Not and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, Not, 'Not', 1)  #135 (line in Coconut source)
                    if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_45[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_46[0]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_4 = True  #135 (line in Coconut source)
            if _coconut_match_check_4:  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  #135 (line in Coconut source)
                y = _coconut_match_set_name_y  #135 (line in Coconut source)

                return Xor(x, y)  #135 (line in Coconut source)

        if not _coconut_match_check_4:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Not):  #136 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Not and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Not, 'Not', 1)  #136 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_48[0]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_4 = True  #136 (line in Coconut source)
            if _coconut_match_check_4:  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)
                y = _coconut_match_set_name_y  #136 (line in Coconut source)

                return Not(Xor(x, y))  #136 (line in Coconut source)

        if not _coconut_match_check_4:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Not):  #137 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Not and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Not, 'Not', 1)  #137 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_50  #137 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #137 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_4 = True  #137 (line in Coconut source)
            if _coconut_match_check_4:  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)
                y = _coconut_match_set_name_y  #137 (line in Coconut source)

                return Not(Xor(x, y))  #137 (line in Coconut source)

        if not _coconut_match_check_4:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #138 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_52  #138 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_53  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_4 = True  #138 (line in Coconut source)
            if _coconut_match_check_4:  #138 (line in Coconut source)
                x = _coconut_match_set_name_x  #138 (line in Coconut source)
                y = _coconut_match_set_name_y  #138 (line in Coconut source)

                return Xor(x, y)  #138 (line in Coconut source)






        if _coconut_match_check_4 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _xor', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




@_coconut_tco  #144 (line in Coconut source)
def _fieldwise(func: _coconut.typing.Callable[..., T.Any], *xs: T.Any) -> T.Any:  #144 (line in Coconut source)
    """A tuple or data type's value, from a function of the fields of others."""  #145 (line in Coconut source)
    _coconut_where_fields_0 = tuple((func(*ys) for ys in zip(*xs)))  #147 (line in Coconut source)


    if (_is_plain_tuple)(xs[0]):  #146 (line in Coconut source)
        return _coconut_where_fields_0  #146 (line in Coconut source)
    return _coconut_tail_call_of(type(xs[0]))(*_coconut_where_fields_0)  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fieldwise)  #144 (line in Coconut source)


def _has_fields(x: T.Any) -> bool:  #150 (line in Coconut source)
    return ((_coconut.isinstance)(x, tuple)  #151 (line in Coconut source)
        and not (_coconut.isinstance)(x, Bit) and  #152 (line in Coconut source)
        not (hasattr)(type(x), "__invert__"))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_fields)  #150 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def not_(x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #157 (line in Coconut source)
        """
    not :: Boolean b => b -> b
    """  #157 (line in Coconut source)

        if (_coconut.isinstance)(x, bool):  #162 (line in Coconut source)
            return T.cast(T.Any, not x)  #162 (line in Coconut source)
        if (_has_fields)(x):  #163 (line in Coconut source)
            return _fieldwise(not_, x)  #163 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #164 (line in Coconut source)
        return ~T.cast(T.Any, _coconut_case_x_4)  #164 (line in Coconut source)


else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('0 x')  #157 (line in Coconut source)
    def not_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
        """
    not :: Boolean b => b -> b
    """  #157 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
        if not _coconut_match_check_5:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_54  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_5 = True  #162 (line in Coconut source)
            if _coconut_match_check_5:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)
                if (_coconut.isinstance)(x, bool):  #162 (line in Coconut source)

                    return T.cast(T.Any, not x)  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_5 = False  #162 (line in Coconut source)

        if not _coconut_match_check_5:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_5 = True  #163 (line in Coconut source)
            if _coconut_match_check_5:  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)
                if (_has_fields)(x):  #163 (line in Coconut source)

                    return _coconut_tail_call_of(_fieldwise)(not_, x)  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_5 = False  #163 (line in Coconut source)

        if not _coconut_match_check_5:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_56  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_5 = True  #164 (line in Coconut source)
            if _coconut_match_check_5:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)

                return ~T.cast(T.Any, x)  #164 (line in Coconut source)



        if _coconut_match_check_5 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def not_[A]', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def and2(x: T.Any, y: T.Any) -> T.Any:  #167 (line in Coconut source)
        """
    (&&) :: Boolean b => b -> b -> b
    """  #167 (line in Coconut source)

        _coconut_case_x_5 = x  #172 (line in Coconut source)
        _coconut_case_y_3 = y  #172 (line in Coconut source)
        if (_has_fields)(_coconut_case_x_5):  #172 (line in Coconut source)
            return _fieldwise(and2, _coconut_case_x_5, _coconut_case_y_3)  #172 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #173 (line in Coconut source)
        return _coconut_case_x_6 & y  #173 (line in Coconut source)


else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #167 (line in Coconut source)
    def and2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    (&&) :: Boolean b => b -> b -> b
    """  #167 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
        if not _coconut_match_check_6:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #172 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #172 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_57  #172 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_58  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_6 = True  #172 (line in Coconut source)
            if _coconut_match_check_6:  #172 (line in Coconut source)
                x = _coconut_match_set_name_x  #172 (line in Coconut source)
                y = _coconut_match_set_name_y  #172 (line in Coconut source)
                if (_has_fields)(x):  #172 (line in Coconut source)

                    return _coconut_tail_call_of(_fieldwise)(and2, x, y)  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_6 = False  #172 (line in Coconut source)

        if not _coconut_match_check_6:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_59  #173 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_60  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_6 = True  #173 (line in Coconut source)
            if _coconut_match_check_6:  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)
                y = _coconut_match_set_name_y  #173 (line in Coconut source)

                return x & y  #173 (line in Coconut source)



        if _coconut_match_check_6 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def and2', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)




if TYPE_CHECKING:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def or2(x: T.Any, y: T.Any) -> T.Any:  #176 (line in Coconut source)
        """
    (||) :: Boolean b => b -> b -> b
    """  #176 (line in Coconut source)

        _coconut_case_x_7 = x  #181 (line in Coconut source)
        _coconut_case_y_4 = y  #181 (line in Coconut source)
        if (_has_fields)(_coconut_case_x_7):  #181 (line in Coconut source)
            return _fieldwise(or2, _coconut_case_x_7, _coconut_case_y_4)  #181 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #182 (line in Coconut source)
        return _coconut_case_x_8 | y  #182 (line in Coconut source)


else:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #176 (line in Coconut source)
    def or2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
        """
    (||) :: Boolean b => b -> b -> b
    """  #176 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #176 (line in Coconut source)
        if not _coconut_match_check_7:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #181 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #181 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_62  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_7 = True  #181 (line in Coconut source)
            if _coconut_match_check_7:  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)
                y = _coconut_match_set_name_y  #181 (line in Coconut source)
                if (_has_fields)(x):  #181 (line in Coconut source)

                    return _coconut_tail_call_of(_fieldwise)(or2, x, y)  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_7 = False  #181 (line in Coconut source)

        if not _coconut_match_check_7:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #182 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_64  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_7 = True  #182 (line in Coconut source)
            if _coconut_match_check_7:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                y = _coconut_match_set_name_y  #182 (line in Coconut source)

                return x | y  #182 (line in Coconut source)



        if _coconut_match_check_7 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def or2', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)




if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def xor(x: T.Any, y: T.Any) -> T.Any:  #185 (line in Coconut source)
        """
    xor :: Boolean b => b -> b -> b
    """  #185 (line in Coconut source)

        _coconut_case_x_9 = x  #190 (line in Coconut source)
        _coconut_case_y_5 = y  #190 (line in Coconut source)
        if (_has_fields)(_coconut_case_x_9):  #190 (line in Coconut source)
            return _fieldwise(xor, _coconut_case_x_9, _coconut_case_y_5)  #190 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #191 (line in Coconut source)
        return _coconut_case_x_10 ^ y  #191 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #185 (line in Coconut source)
    def xor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    xor :: Boolean b => b -> b -> b
    """  #185 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_8:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #190 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_65  #190 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_66  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_8 = True  #190 (line in Coconut source)
            if _coconut_match_check_8:  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)
                y = _coconut_match_set_name_y  #190 (line in Coconut source)
                if (_has_fields)(x):  #190 (line in Coconut source)

                    return _coconut_tail_call_of(_fieldwise)(xor, x, y)  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_8 = False  #190 (line in Coconut source)

        if not _coconut_match_check_8:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_67  #191 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_68  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_8 = True  #191 (line in Coconut source)
            if _coconut_match_check_8:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)
                y = _coconut_match_set_name_y  #191 (line in Coconut source)

                return x ^ y  #191 (line in Coconut source)



        if _coconut_match_check_8 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def xor', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def implies(x: T.Any, y: T.Any) -> T.Any:  #194 (line in Coconut source)
    """
    (==>) :: Boolean b => b -> b -> b
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of((or2))(not_(x), y)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #194 (line in Coconut source)


_coconut_op_U26_U26 = and2  #201 (line in Coconut source)
_coconut_op_U7c_U7c = or2  #202 (line in Coconut source)
_coconut_op_U3d_U3d_U3e = implies  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def and_(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #206 (line in Coconut source)
    """
    and :: (Boolean b, Foldable t) => t b -> b
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_conjunction)(list(xs))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #206 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def _conjunction(xs: T.List[T.Any]) -> T.Any:  #213 (line in Coconut source)

        if len(xs) == 0:  #215 (line in Coconut source)
            return true  #215 (line in Coconut source)
        if all_bits(xs):  #216 (line in Coconut source)
            return _and_all(xs)  #216 (line in Coconut source)
        return reduce(and2, xs)  #217 (line in Coconut source)


else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.List[T.Any]', "return": 'T.Any'})  #213 (line in Coconut source)
    def _conjunction(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
        if not _coconut_match_check_9:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #215 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_69  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_9 = True  #215 (line in Coconut source)
            if _coconut_match_check_9:  #215 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #215 (line in Coconut source)
                if len(xs) == 0:  #215 (line in Coconut source)

                    return true  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_9 = False  #215 (line in Coconut source)

        if not _coconut_match_check_9:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #216 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_70  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_9 = True  #216 (line in Coconut source)
            if _coconut_match_check_9:  #216 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #216 (line in Coconut source)
                if all_bits(xs):  #216 (line in Coconut source)

                    return _coconut_tail_call_of(_and_all)(xs)  #216 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_match_check_9 = False  #216 (line in Coconut source)

        if not _coconut_match_check_9:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #217 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_71  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_9 = True  #217 (line in Coconut source)
            if _coconut_match_check_9:  #217 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #217 (line in Coconut source)

                return reduce(and2, xs)  #217 (line in Coconut source)



        if _coconut_match_check_9 is False:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _conjunction', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)




@_coconut_tco  #220 (line in Coconut source)
def all_bits(xs: _coconut.typing.Sequence[T.Any]) -> bool:  #220 (line in Coconut source)
    return _coconut_tail_call_of(_every)(((_coconut.isinstance)(x, Bit) for x in xs))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_bits)  #220 (line in Coconut source)


def _and_all(xs: _coconut.typing.Sequence[Bit]) -> Bit:  #223 (line in Coconut source)
    """All of xs in one And, made at once rather than by adding one at a time."""  #224 (line in Coconut source)
    _coconut_where_flat_0 = [y for x in xs for y in (x.bits if (_coconut.isinstance)(x, And) else (x,))]  #228 (line in Coconut source)
    _coconut_where_vars__0 = [x for x in _coconut_where_flat_0 if (_coconut.isinstance)(x, Var)]  #229 (line in Coconut source)
    _coconut_where_kept_0 = [x for x in _coconut_where_flat_0 if not ((_coconut.isinstance)(x, Var) and x == true)]  #230 (line in Coconut source)


    return false if _some((x == false for x in _coconut_where_vars__0)) else true if not _coconut_where_kept_0 else (  #225 (line in Coconut source)
        _coconut_where_kept_0[0] if len(_coconut_where_kept_0) == 1 else And(tuple(_coconut_where_kept_0)))  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_all)  #223 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def or_(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #233 (line in Coconut source)
    """
    or :: (Boolean b, Foldable t) => t b -> b
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of((not_))(  #237 (line in Coconut source)
        (and_)(  #240 (line in Coconut source)
        (map)(not_, xs)))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #233 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def nand(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #245 (line in Coconut source)
    """
    nand :: (Boolean b, Foldable t) => t b -> b
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(not_)(and_(xs))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nand)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def nor(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #252 (line in Coconut source)
    """
    nor :: (Boolean b, Foldable t) => t b -> b
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(not_)(or_(xs))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nor)  #252 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> T.Any:  #259 (line in Coconut source)
    """
    all :: (Boolean b, Foldable t) => (a -> b) -> t a -> b
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(and_)(map(pred, xs))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #259 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> T.Any:  #266 (line in Coconut source)
    """
    any :: (Boolean b, Foldable t) => (a -> b) -> t a -> b
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(or_)(map(pred, xs))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #266 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def choose(ifFalse: _coconut_typevar_B_0, ifTrue: _coconut_typevar_B_0, selector: T.Any) -> _coconut_typevar_B_0:  #273 (line in Coconut source)
        """
    choose :: Boolean b => b -> b -> b -> b
    -- the first of two if a third is false, and the second if it's true. The selector can also
    -- be a Bit when the others have several fields
    """  #273 (line in Coconut source)

        _coconut_case_s_0 = selector  #280 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_s_0, bool):  #280 (line in Coconut source)
            _coconut_case_x_11 = ifFalse  #280 (line in Coconut source)
            _coconut_case_y_6 = ifTrue  #280 (line in Coconut source)
            return _coconut_case_y_6 if _coconut_case_s_0 else _coconut_case_x_11  #280 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Bit, _coconut.typing.cast(Bit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #281 (line in Coconut source)
        if _coconut.is_instance(ifFalse, _coconut_case_instance_0):  #281 (line in Coconut source)
            _coconut_case_x_12 = ifFalse  #281 (line in Coconut source)
            _coconut_case_y_7 = ifTrue  #281 (line in Coconut source)
            _coconut_case_s_1 = selector  #281 (line in Coconut source)
            return T.cast(T.Any, _mux(_coconut_case_x_12, asBit(T.cast(T.Any, _coconut_case_y_7)), _coconut_case_s_1))  #281 (line in Coconut source)
        if _coconut.isinstance(ifFalse, bool):  #282 (line in Coconut source)
            _coconut_case_x_13 = ifFalse  #282 (line in Coconut source)
            _coconut_case_y_8 = ifTrue  #282 (line in Coconut source)
            _coconut_case_s_2 = selector  #282 (line in Coconut source)
            return T.cast(  #282 (line in Coconut source)
                T.Any, _mux(asBit(_coconut_case_x_13), asBit(T.cast(T.Any, _coconut_case_y_8)), _coconut_case_s_2))  #283 (line in Coconut source)
        _coconut_case_s_3 = selector  #285 (line in Coconut source)
        if (_has_fields)(ifFalse) and (_coconut.isinstance)(_coconut_case_s_3, Bit):  #285 (line in Coconut source)
            _coconut_case_x_14 = ifFalse  #285 (line in Coconut source)
            _coconut_case_y_9 = ifTrue  #285 (line in Coconut source)
            return _fieldwise(  #285 (line in Coconut source)
                _coconut_complex_partial(choose, {2: _coconut_case_s_3}, 3, ()), _coconut_case_x_14, _coconut_case_y_9)  #286 (line in Coconut source)
        _coconut_case_x_15 = _coconut_case_s_4 = _coconut_sentinel  #288 (line in Coconut source)
        if (_has_fields)(_coconut_case_x_15):  #288 (line in Coconut source)
            _coconut_case_y_10 = ifTrue  #288 (line in Coconut source)
            return _fieldwise(choose, _coconut_case_x_15, _coconut_case_y_10, _coconut_case_s_4)  #288 (line in Coconut source)
        _coconut_case_x_16 = _coconut_case_s_5 = _coconut_sentinel  #289 (line in Coconut source)
        _coconut_case_y_11 = ifTrue  #289 (line in Coconut source)
        return (or2)(((and2)(_coconut_case_x_16, not_(_coconut_case_s_5))), ((and2)(_coconut_case_y_11, _coconut_case_s_5)))  #289 (line in Coconut source)


else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('3 ifFalse, ifTrue, selector', {"selector": 'T.Any'})  #273 (line in Coconut source)
    def choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """
    choose :: Boolean b => b -> b -> b -> b
    -- the first of two if a third is false, and the second if it's true. The selector can also
    -- be a Bit when the others have several fields
    """  #273 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_10:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #280 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #280 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #280 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72  #280 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_73  #280 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_74  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_10 = True  #280 (line in Coconut source)
            if _coconut_match_check_10:  #280 (line in Coconut source)
                x = _coconut_match_set_name_x  #280 (line in Coconut source)
                y = _coconut_match_set_name_y  #280 (line in Coconut source)
                s = _coconut_match_set_name_s  #280 (line in Coconut source)
                if (_coconut.isinstance)(s, bool):  #280 (line in Coconut source)

                    return y if s else x  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_10 = False  #280 (line in Coconut source)

        if not _coconut_match_check_10:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #281 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #281 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #281 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_75, Bit):  #281 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_75  #281 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_76  #281 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_77  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_10 = True  #281 (line in Coconut source)
            if _coconut_match_check_10:  #281 (line in Coconut source)
                x = _coconut_match_set_name_x  #281 (line in Coconut source)
                y = _coconut_match_set_name_y  #281 (line in Coconut source)
                s = _coconut_match_set_name_s  #281 (line in Coconut source)

                return T.cast(T.Any, _mux(x, asBit(T.cast(T.Any, y)), s))  #281 (line in Coconut source)

        if not _coconut_match_check_10:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #282 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #282 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #282 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_78, bool):  #282 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_78  #282 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_79  #282 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_80  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_10 = True  #282 (line in Coconut source)
            if _coconut_match_check_10:  #282 (line in Coconut source)
                x = _coconut_match_set_name_x  #282 (line in Coconut source)
                y = _coconut_match_set_name_y  #282 (line in Coconut source)
                s = _coconut_match_set_name_s  #282 (line in Coconut source)

                return T.cast(  #282 (line in Coconut source)
                    T.Any, _mux(asBit(x), asBit(T.cast(T.Any, y)), s))  #283 (line in Coconut source)

        if not _coconut_match_check_10:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #285 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #285 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_81  #285 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_82  #285 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_83  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_10 = True  #285 (line in Coconut source)
            if _coconut_match_check_10:  #285 (line in Coconut source)
                x = _coconut_match_set_name_x  #285 (line in Coconut source)
                y = _coconut_match_set_name_y  #285 (line in Coconut source)
                s = _coconut_match_set_name_s  #285 (line in Coconut source)
                if (_has_fields)(x) and (_coconut.isinstance)(s, Bit):  #285 (line in Coconut source)

                    return _coconut_tail_call_of(_fieldwise)(_coconut_complex_partial(  #285 (line in Coconut source)
                        choose, {2: s}, 3, ()), x, y)  #286 (line in Coconut source)
                else:  #285 (line in Coconut source)
                    _coconut_match_check_10 = False  #285 (line in Coconut source)

        if not _coconut_match_check_10:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #288 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #288 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #288 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_84  #288 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_85  #288 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_86  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_10 = True  #288 (line in Coconut source)
            if _coconut_match_check_10:  #288 (line in Coconut source)
                x = _coconut_match_set_name_x  #288 (line in Coconut source)
                y = _coconut_match_set_name_y  #288 (line in Coconut source)
                s = _coconut_match_set_name_s  #288 (line in Coconut source)
                if (_has_fields)(x):  #288 (line in Coconut source)

                    return _coconut_tail_call_of(_fieldwise)(choose, x, y, s)  #288 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut_match_check_10 = False  #288 (line in Coconut source)

        if not _coconut_match_check_10:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #289 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #289 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #289 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_87  #289 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_88  #289 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_89  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_10 = True  #289 (line in Coconut source)
            if _coconut_match_check_10:  #289 (line in Coconut source)
                x = _coconut_match_set_name_x  #289 (line in Coconut source)
                y = _coconut_match_set_name_y  #289 (line in Coconut source)
                s = _coconut_match_set_name_s  #289 (line in Coconut source)

                return _coconut_tail_call_of((or2))(((and2)(x, not_(s))), ((and2)(y, s)))  #289 (line in Coconut source)



        if _coconut_match_check_10 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choose[B]', _coconut_match_args, _coconut_match_kwargs)  #273 (line in Coconut source)




if TYPE_CHECKING:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def _mux(ifFalse: Bit, ifTrue: Bit, selector: Bit) -> Bit:  #292 (line in Coconut source)

        if _coconut.isinstance(selector, Var) and _coconut.bool():  #294 (line in Coconut source)
            _coconut_case_x_17 = ifFalse  #294 (line in Coconut source)
            return _coconut_case_x_17  #294 (line in Coconut source)
        if _coconut.isinstance(selector, Var) and _coconut.bool():  #295 (line in Coconut source)
            _coconut_case_y_12 = ifTrue  #295 (line in Coconut source)
            return _coconut_case_y_12  #295 (line in Coconut source)
        if _coconut.isinstance(selector, Not):  #296 (line in Coconut source)
            _coconut_case_s_6 = selector.bit  #296 (line in Coconut source)
            _coconut_case_x_18 = ifFalse  #296 (line in Coconut source)
            _coconut_case_y_13 = ifTrue  #296 (line in Coconut source)
            return _mux(_coconut_case_y_13, _coconut_case_x_18, _coconut_case_s_6)  #296 (line in Coconut source)
        _coconut_case_x_19 = ifFalse  #297 (line in Coconut source)
        _coconut_case_y_14 = ifTrue  #297 (line in Coconut source)
        _coconut_case_s_7 = selector  #297 (line in Coconut source)
        return Mux(_coconut_case_x_19, _coconut_case_y_14, _coconut_case_s_7)  #297 (line in Coconut source)


# Turning Bits into clauses. A Bit can share parts with others and with itself, so what has been
#  done is kept in the SAT by the parts' ids, and each part is only gone through once. It can
#  also be nested deeply (a sum's last bit depends on all of the others), so the parts to do are
#  on a stack, a linked list of them.


else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('3 ifFalse, ifTrue, selector', {"ifFalse": 'Bit', "ifTrue": 'Bit', "selector": 'Bit', "return": 'Bit'})  #292 (line in Coconut source)
    def _mux(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)

        while True:  #292 (line in Coconut source)
            _coconut_match_check_11 = False  # type: _coconut.bool  #292 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
            if not _coconut_match_check_11:  #294 (line in Coconut source)
                if not TYPE_CHECKING:  #294 (line in Coconut source)
                    _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[2], Var)) if _coconut_match_args_len == 3 else False  #294 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_3:  #294 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #294 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #294 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_args[2]  #294 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_90, Var)):  #294 (line in Coconut source)
                            _coconut_match_temp_91 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is Var and _coconut.len(_coconut_match_temp_90) == 1 else _coconut_match_data_fields(_coconut_match_temp_90, Var, 'Var', 1)  #294 (line in Coconut source)
                            if (_coconut_match_temp_91 is not None) and (_coconut_match_temp_91[0] == literalFalse):  #294 (line in Coconut source)
                                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                                    _coconut_match_check_11 = True  #294 (line in Coconut source)
                    if _coconut_match_check_11:  #294 (line in Coconut source)
                        x = _coconut_match_set_name_x  #294 (line in Coconut source)

                        return x  #294 (line in Coconut source)

            if not _coconut_match_check_11:  #295 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_3:  #295 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("y" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_args[1]  #295 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_args[2]  #295 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_92, Var)):  #295 (line in Coconut source)
                            _coconut_match_temp_93 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is Var and _coconut.len(_coconut_match_temp_92) == 1 else _coconut_match_data_fields(_coconut_match_temp_92, Var, 'Var', 1)  #295 (line in Coconut source)
                            if (_coconut_match_temp_93 is not None) and (_coconut_match_temp_93[0] == literalTrue):  #295 (line in Coconut source)
                                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                                    _coconut_match_check_11 = True  #295 (line in Coconut source)
                    if _coconut_match_check_11:  #295 (line in Coconut source)
                        y = _coconut_match_set_name_y  #295 (line in Coconut source)

                        return y  #295 (line in Coconut source)

            if not _coconut_match_check_11:  #296 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("y" not in _coconut_match_kwargs):  #296 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #296 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_args[1]  #296 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[2]  #296 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_94, Not):  #296 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_temp_94 if _coconut_type(_coconut_match_temp_94) is Not and _coconut.len(_coconut_match_temp_94) == 1 else _coconut_match_data_fields(_coconut_match_temp_94, Not, 'Not', 1)  #296 (line in Coconut source)
                        if _coconut_match_temp_95 is not None:  #296 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_95[0]  #296 (line in Coconut source)
                            if not _coconut_match_kwargs:  #296 (line in Coconut source)
                                _coconut_match_check_11 = True  #296 (line in Coconut source)
                if _coconut_match_check_11:  #296 (line in Coconut source)
                    x = _coconut_match_set_name_x  #296 (line in Coconut source)
                    y = _coconut_match_set_name_y  #296 (line in Coconut source)
                    s = _coconut_match_set_name_s  #296 (line in Coconut source)

                    try:  #296 (line in Coconut source)
                        _coconut_tre_check_0 = _mux is _coconut_recursive_func_0  #296 (line in Coconut source)
                    except _coconut.NameError:  #296 (line in Coconut source)
                        _coconut_tre_check_0 = False  #296 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #296 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (y, x, s,), {}  #296 (line in Coconut source)
                        continue  #296 (line in Coconut source)
                    else:  #296 (line in Coconut source)
                        return _coconut_tail_call_of(_mux)(y, x, s)  #296 (line in Coconut source)


            if not _coconut_match_check_11:  #297 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #297 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #297 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #297 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_96  #297 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_97  #297 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_98  #297 (line in Coconut source)
                    if not _coconut_match_kwargs:  #297 (line in Coconut source)
                        _coconut_match_check_11 = True  #297 (line in Coconut source)
                if _coconut_match_check_11:  #297 (line in Coconut source)
                    x = _coconut_match_set_name_x  #297 (line in Coconut source)
                    y = _coconut_match_set_name_y  #297 (line in Coconut source)
                    s = _coconut_match_set_name_s  #297 (line in Coconut source)

                    return Mux(x, y, s)  #297 (line in Coconut source)









            if _coconut_match_check_11 is False:  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _mux', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            return None  #292 (line in Coconut source)

    _coconut_recursive_func_0 = _mux  #292 (line in Coconut source)



if TYPE_CHECKING:  #306 (line in Coconut source)
    def _parts(x: Bit) -> _coconut.typing.Sequence[Bit]:  #306 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #306 (line in Coconut source)
            if _coconut.isinstance(x, And) or _coconut.isinstance(x, Xor) or _coconut.isinstance(x, Mux) or _coconut.isinstance(x, Not) or _coconut.isinstance(x, Var) or _coconut.isinstance(x, Run):  #306 (line in Coconut source)
                pass  #306 (line in Coconut source)
            else:  #306 (line in Coconut source)
                _coconut.match_must_be_total(x)  #306 (line in Coconut source)
        if _coconut.isinstance(x, And):  #308 (line in Coconut source)
            xs = x.bits  #308 (line in Coconut source)
            return xs  #308 (line in Coconut source)
        if _coconut.isinstance(x, Xor):  #309 (line in Coconut source)
            _coconut_case_x_20 = x.left  #309 (line in Coconut source)
            _coconut_case_y_15 = x.right  #309 (line in Coconut source)
            return (_coconut_case_x_20, _coconut_case_y_15)  #309 (line in Coconut source)
        if _coconut.isinstance(x, Mux):  #310 (line in Coconut source)
            _coconut_case_x_21 = x.ifFalse  #310 (line in Coconut source)
            _coconut_case_y_16 = x.ifTrue  #310 (line in Coconut source)
            s = x.selector  #310 (line in Coconut source)
            return (_coconut_case_x_21, _coconut_case_y_16, s)  #310 (line in Coconut source)
        if _coconut.isinstance(x, Not):  #311 (line in Coconut source)
            _coconut_case_x_22 = x.bit  #311 (line in Coconut source)
            return (_coconut_case_x_22,)  #311 (line in Coconut source)
        if _coconut.isinstance(x, Var):  #312 (line in Coconut source)
            return ()  #312 (line in Coconut source)
        if _coconut.isinstance(x, Run):  #313 (line in Coconut source)
            return ()  #313 (line in Coconut source)


        raise _coconut.NotImplementedError  #306 (line in Coconut source)
else:  #306 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Bit', "return": '_coconut.typing.Sequence[Bit]'})  #306 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #306 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #306 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #306 (line in Coconut source)
        if not _coconut_match_check_12:  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, And):  #308 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_temp_99 if _coconut_type(_coconut_match_temp_99) is And and _coconut.len(_coconut_match_temp_99) == 1 else _coconut_match_data_fields(_coconut_match_temp_99, And, 'And', 1)  #308 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #308 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_100[0]  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_12 = True  #308 (line in Coconut source)
            if _coconut_match_check_12:  #308 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #308 (line in Coconut source)

                return xs  #308 (line in Coconut source)

        if not _coconut_match_check_12:  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0]  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, Xor):  #309 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_temp_101 if _coconut_type(_coconut_match_temp_101) is Xor and _coconut.len(_coconut_match_temp_101) == 2 else _coconut_match_data_fields(_coconut_match_temp_101, Xor, 'Xor', 2)  #309 (line in Coconut source)
                    if _coconut_match_temp_102 is not None:  #309 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_102[0]  #309 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_102[1]  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_12 = True  #309 (line in Coconut source)
            if _coconut_match_check_12:  #309 (line in Coconut source)
                x = _coconut_match_set_name_x  #309 (line in Coconut source)
                y = _coconut_match_set_name_y  #309 (line in Coconut source)

                return (x, y)  #309 (line in Coconut source)

        if not _coconut_match_check_12:  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Mux):  #310 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_temp_103 if _coconut_type(_coconut_match_temp_103) is Mux and _coconut.len(_coconut_match_temp_103) == 3 else _coconut_match_data_fields(_coconut_match_temp_103, Mux, 'Mux', 3)  #310 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_104[0]  #310 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_104[1]  #310 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_104[2]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_12 = True  #310 (line in Coconut source)
            if _coconut_match_check_12:  #310 (line in Coconut source)
                x = _coconut_match_set_name_x  #310 (line in Coconut source)
                y = _coconut_match_set_name_y  #310 (line in Coconut source)
                s = _coconut_match_set_name_s  #310 (line in Coconut source)

                return (x, y, s)  #310 (line in Coconut source)

        if not _coconut_match_check_12:  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Not):  #311 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_temp_105 if _coconut_type(_coconut_match_temp_105) is Not and _coconut.len(_coconut_match_temp_105) == 1 else _coconut_match_data_fields(_coconut_match_temp_105, Not, 'Not', 1)  #311 (line in Coconut source)
                    if _coconut_match_temp_106 is not None:  #311 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_106[0]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_12 = True  #311 (line in Coconut source)
            if _coconut_match_check_12:  #311 (line in Coconut source)
                x = _coconut_match_set_name_x  #311 (line in Coconut source)

                return (x,)  #311 (line in Coconut source)

        if not _coconut_match_check_12:  #312 (line in Coconut source)
            if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_107, Var):  #312 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_temp_107 if _coconut_type(_coconut_match_temp_107) is Var and _coconut.len(_coconut_match_temp_107) == 1 else _coconut_match_data_fields(_coconut_match_temp_107, Var, 'Var', 1)  #312 (line in Coconut source)
                    if _coconut_match_temp_108 is not None:  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_12 = True  #312 (line in Coconut source)
            if _coconut_match_check_12:  #312 (line in Coconut source)

                return ()  #312 (line in Coconut source)

        if not _coconut_match_check_12:  #313 (line in Coconut source)
            if _coconut_match_args_len == 1:  #313 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_109, Run):  #313 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_temp_109 if _coconut_type(_coconut_match_temp_109) is Run and _coconut.len(_coconut_match_temp_109) == 1 else _coconut_match_data_fields(_coconut_match_temp_109, Run, 'Run', 1)  #313 (line in Coconut source)
                    if _coconut_match_temp_110 is not None:  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_12 = True  #313 (line in Coconut source)
            if _coconut_match_check_12:  #313 (line in Coconut source)

                return ()  #313 (line in Coconut source)



        if _coconut_match_check_12 is False:  #306 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #306 (line in Coconut source)




if TYPE_CHECKING:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def _known(s: SAT, x: Bit) -> _coconut.typing.Optional[Literal]:  #316 (line in Coconut source)
        """A Bit's literal, if it has one already."""  #316 (line in Coconut source)

        if _coconut.isinstance(x, Var):  #319 (line in Coconut source)
            literal = x.literal  #319 (line in Coconut source)
            return literal  #319 (line in Coconut source)
        if _coconut.isinstance(x, Not):  #320 (line in Coconut source)
            _coconut_case_x_23 = x.bit  #320 (line in Coconut source)
            _coconut_where_known_0 = _known(s, _coconut_case_x_23)  #321 (line in Coconut source)
            return None if _coconut_where_known_0 is None else negateLiteral(_coconut_where_known_0)  #320 (line in Coconut source)

        return namedLiteral(x, s)  #322 (line in Coconut source)


else:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('0 s, x', {"s": 'SAT', "x": 'Bit', "return": '_coconut.typing.Optional[Literal]'})  #316 (line in Coconut source)
    def _known(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)
        """A Bit's literal, if it has one already."""  #316 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        if not _coconut_match_check_13:  #319 (line in Coconut source)
            if _coconut_match_args_len == 2:  #319 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[1]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_111, Var):  #319 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_temp_111 if _coconut_type(_coconut_match_temp_111) is Var and _coconut.len(_coconut_match_temp_111) == 1 else _coconut_match_data_fields(_coconut_match_temp_111, Var, 'Var', 1)  #319 (line in Coconut source)
                    if _coconut_match_temp_112 is not None:  #319 (line in Coconut source)
                        _coconut_match_set_name_literal = _coconut_match_temp_112[0]  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_13 = True  #319 (line in Coconut source)
            if _coconut_match_check_13:  #319 (line in Coconut source)
                literal = _coconut_match_set_name_literal  #319 (line in Coconut source)

                return literal  #319 (line in Coconut source)

        if not _coconut_match_check_13:  #320 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[1]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_113, Not):  #320 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_temp_113 if _coconut_type(_coconut_match_temp_113) is Not and _coconut.len(_coconut_match_temp_113) == 1 else _coconut_match_data_fields(_coconut_match_temp_113, Not, 'Not', 1)  #320 (line in Coconut source)
                    if _coconut_match_temp_114 is not None:  #320 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_114[0]  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_13 = True  #320 (line in Coconut source)
            if _coconut_match_check_13:  #320 (line in Coconut source)
                s = _coconut_match_set_name_s  #320 (line in Coconut source)
                x = _coconut_match_set_name_x  #320 (line in Coconut source)

                _coconut_where_known_0 = _known(s, x)  #321 (line in Coconut source)
                if _coconut_where_known_0 is None:  #320 (line in Coconut source)
                    return None  #320 (line in Coconut source)
                return _coconut_tail_call_of(negateLiteral)(_coconut_where_known_0)  #320 (line in Coconut source)


        if not _coconut_match_check_13:  #322 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #322 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #322 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_115  #322 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_116  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_13 = True  #322 (line in Coconut source)
            if _coconut_match_check_13:  #322 (line in Coconut source)
                s = _coconut_match_set_name_s  #322 (line in Coconut source)
                x = _coconut_match_set_name_x  #322 (line in Coconut source)

                return _coconut_tail_call_of(namedLiteral)(x, s)  #322 (line in Coconut source)



        if _coconut_match_check_13 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _known', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)




@_coconut_tco  #325 (line in Coconut source)
def _define(todo: T.Any, s: SAT) -> SAT:  #325 (line in Coconut source)
    """Give literals to all of the Bits in todo, and to the parts of them."""  #326 (line in Coconut source)
    while True:  #325 (line in Coconut source)
        if todo is None:  #327 (line in Coconut source)
            return s  #328 (line in Coconut source)
        x, rest = todo  #329 (line in Coconut source)
        if _known(s, x) is not None:  #330 (line in Coconut source)
            try:  #331 (line in Coconut source)
                _coconut_tre_check_0 = _define is _coconut_recursive_func_1  #331 (line in Coconut source)
            except _coconut.NameError:  #331 (line in Coconut source)
                _coconut_tre_check_0 = False  #331 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #331 (line in Coconut source)
                (todo, s,) = (rest, s,)  #331 (line in Coconut source)
                continue  #331 (line in Coconut source)
            else:  #331 (line in Coconut source)
                return _coconut_tail_call_of(_define)(rest, s)  #331 (line in Coconut source)

        _coconut_match_to_0 = x  #332 (line in Coconut source)
        _coconut_match_check_14 = False  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #332 (line in Coconut source)
            action = _coconut.unmatched  #332 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Run):  #332 (line in Coconut source)
            _coconut_match_temp_117 = _coconut_match_to_0 if _coconut_type(_coconut_match_to_0) is Run and _coconut.len(_coconut_match_to_0) == 1 else _coconut_match_data_fields(_coconut_match_to_0, Run, 'Run', 1)  #332 (line in Coconut source)
            if _coconut_match_temp_117 is not None:  #332 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_117[0]  #332 (line in Coconut source)
                _coconut_match_check_14 = True  #332 (line in Coconut source)
        if _coconut_match_check_14:  #332 (line in Coconut source)
            action = _coconut_match_set_name_action  #332 (line in Coconut source)
        if _coconut_match_check_14:  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                assert _coconut.isinstance(x, Run)  #332 (line in Coconut source)
            bit, new = runState(action, s)  #333 (line in Coconut source)
            literal, newer = runBit_(bit, new)  #334 (line in Coconut source)
            try:  #335 (line in Coconut source)
                _coconut_tre_check_0 = _define is _coconut_recursive_func_1  #335 (line in Coconut source)
            except _coconut.NameError:  #335 (line in Coconut source)
                _coconut_tre_check_0 = False  #335 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #335 (line in Coconut source)
                (todo, s,) = (rest, nameLiteral(x, literal, newer),)  #335 (line in Coconut source)
                continue  #335 (line in Coconut source)
            else:  #335 (line in Coconut source)
                return _coconut_tail_call_of(_define)(rest, nameLiteral(x, literal, newer))  #335 (line in Coconut source)

        elif TYPE_CHECKING:  #335 (line in Coconut source)
            assert not _coconut.isinstance(x, Run)  #335 (line in Coconut source)
        missing = [part for part in _parts(x) if _known(s, part) is None]  #336 (line in Coconut source)
        if missing:  #337 (line in Coconut source)
            return _coconut_tail_call_of(_define)(reduce(lambda others, part: (part, others), missing, todo), s)  #338 (line in Coconut source)
        return _coconut_tail_call_of(_define)(rest, _defined(x, s))  #339 (line in Coconut source)
        return None  #325 (line in Coconut source)


_coconut_recursive_func_1 = _define  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_define)  #325 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _defined(x: Bit, s: SAT) -> SAT:  #342 (line in Coconut source)
    """Give a Bit whose parts all have literals one of its own."""  #343 (line in Coconut source)
    parts = [T.cast(Literal, _known(s, part)) for part in _parts(x)]  #344 (line in Coconut source)
    out, new = newLiteral(s)  #345 (line in Coconut source)
    named = nameLiteral(x, out, new)  #346 (line in Coconut source)
    return _coconut_tail_call_of(named._replace)(  #347 (line in Coconut source)
        formula=named.formula.__mappend__(_clauses(x, out, parts)))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #342 (line in Coconut source)


if TYPE_CHECKING:  #352 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    def _clauses(x: Bit, out: Literal, parts: T.List[Literal]) -> Formula:  #352 (line in Coconut source)

        if _coconut.isinstance(x, Xor):  #354 (line in Coconut source)
            return formulaXor(out, *parts)  #354 (line in Coconut source)
        if _coconut.isinstance(x, Mux):  #355 (line in Coconut source)
            return formulaMux(out, *parts)  #355 (line in Coconut source)
        return formulaAnd(out, parts)  #356 (line in Coconut source)


else:  #352 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    @_coconut_match_params('1 x, out, parts', {"x": 'Bit', "out": 'Literal', "parts": 'T.List[Literal]', "return": 'Formula'})  #352 (line in Coconut source)
    def _clauses(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #352 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #352 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #352 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #352 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #352 (line in Coconut source)
        if not _coconut_match_check_15:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #354 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_118, Xor):  #354 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_temp_118 if _coconut_type(_coconut_match_temp_118) is Xor and _coconut.len(_coconut_match_temp_118) == 2 else _coconut_match_data_fields(_coconut_match_temp_118, Xor, 'Xor', 2)  #354 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_match_temp_119  #354 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_120  #354 (line in Coconut source)
                    if _coconut_match_temp_121 is not None:  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_15 = True  #354 (line in Coconut source)
            if _coconut_match_check_15:  #354 (line in Coconut source)
                out = _coconut_match_set_name_out  #354 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #354 (line in Coconut source)

                return _coconut_tail_call_of(formulaXor)(out, *parts)  #354 (line in Coconut source)

        if not _coconut_match_check_15:  #355 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #355 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #355 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0]  #355 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #355 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_122, Mux):  #355 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_temp_122 if _coconut_type(_coconut_match_temp_122) is Mux and _coconut.len(_coconut_match_temp_122) == 3 else _coconut_match_data_fields(_coconut_match_temp_122, Mux, 'Mux', 3)  #355 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_match_temp_123  #355 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_124  #355 (line in Coconut source)
                    if _coconut_match_temp_125 is not None:  #355 (line in Coconut source)
                        if not _coconut_match_kwargs:  #355 (line in Coconut source)
                            _coconut_match_check_15 = True  #355 (line in Coconut source)
            if _coconut_match_check_15:  #355 (line in Coconut source)
                out = _coconut_match_set_name_out  #355 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #355 (line in Coconut source)

                return _coconut_tail_call_of(formulaMux)(out, *parts)  #355 (line in Coconut source)

        if not _coconut_match_check_15:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #356 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #356 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_126  #356 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_127  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_15 = True  #356 (line in Coconut source)
            if _coconut_match_check_15:  #356 (line in Coconut source)
                out = _coconut_match_set_name_out  #356 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #356 (line in Coconut source)

                return _coconut_tail_call_of(formulaAnd)(out, parts)  #356 (line in Coconut source)



        if _coconut_match_check_15 is False:  #352 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clauses', _coconut_match_args, _coconut_match_kwargs)  #352 (line in Coconut source)




def runBit_(x: Bit, s: SAT) -> (_coconut.typing.Tuple[Literal, SAT]):  #359 (line in Coconut source)
    """runBit, as a function of the SAT."""  #360 (line in Coconut source)
    _coconut_where_new_0 = _define((x, None), s)  #362 (line in Coconut source)


    return (T.cast(Literal, _known(_coconut_where_new_0, x)), _coconut_where_new_0)  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBit_)  #359 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def runBit(x: Bit) -> State[T.Any, Literal]:  #365 (line in Coconut source)
    """
    runBit :: MonadSAT s m => Bit -> m Literal
    -- a literal that has to be the same as a Bit
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(withSAT)(_coconut_partial(runBit_, x))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBit)  #365 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _asserted(s: SAT, x: Bit) -> SAT:  #373 (line in Coconut source)
    if (_coconut.isinstance)(x, And):  #374 (line in Coconut source)
        return reduce(_asserted, x.bits, s)  #375 (line in Coconut source)
    literal, new = runBit_(x, s)  #376 (line in Coconut source)
    return _coconut_tail_call_of(new._replace)(formula=new.formula.__mappend__(formulaLiteral(literal)))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asserted)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def assert_(x: _coconut.typing.Union[Bit, bool]) -> State[T.Any, Unit]:  #380 (line in Coconut source)
    """
    assert :: MonadSAT s m => Bit -> m ()
    -- that a Bit has to be true in any solution
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(withSAT)(lambda s: ((), _asserted(s, asBit(x))))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #380 (line in Coconut source)


__all__ = ["_coconut_op_U26_U26", "_coconut_op_U7c_U7c", "_coconut_op_U3d_U3d_U3e",  #388 (line in Coconut source)
    "Bit",  #392 (line in Coconut source)
    "And",  #393 (line in Coconut source)
    "Xor",  #394 (line in Coconut source)
    "Mux",  #395 (line in Coconut source)
    "Not",  #396 (line in Coconut source)
    "Var",  #397 (line in Coconut source)
    "Run",  #398 (line in Coconut source)
    "assert_",  #399 (line in Coconut source)
    "runBit",  #400 (line in Coconut source)
    "asBit",  #401 (line in Coconut source)
    "bool_",  #402 (line in Coconut source)
    "true",  #403 (line in Coconut source)
    "false",  #404 (line in Coconut source)
    "and2",  #405 (line in Coconut source)
    "or2",  #406 (line in Coconut source)
    "implies",  #407 (line in Coconut source)
    "not_",  #408 (line in Coconut source)
    "and_",  #409 (line in Coconut source)
    "or_",  #410 (line in Coconut source)
    "nand",  #411 (line in Coconut source)
    "nor",  #412 (line in Coconut source)
    "all",  #413 (line in Coconut source)
    "any",  #414 (line in Coconut source)
    "xor",  #415 (line in Coconut source)
    "choose"]  #416 (line in Coconut source)
