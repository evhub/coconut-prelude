#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdfd131da

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Test/Tasty/Patterns/Eval.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Patterns.Eval: evaluating patterns.

A computation (Haskell's M a) is a function from a path's fields:

    withFields(["Lists", "sort"], eval(ERE("sort")) ..> asB) == Right(True)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import re as _re  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from operator import add as _add  #11 (line in Coconut source)
from operator import sub as _sub  #11 (line in Coconut source)

from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Path  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NF  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Add  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Sub  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Neg  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Not  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LT  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import GT  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LE  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import GE  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NE  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Or  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Concat  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Match  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NoMatch  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import If  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ERE  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ToUpperFn  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ToLowerFn  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LengthFn  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import MatchFn  #14 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import SubstrFn  #14 (line in Coconut source)


class _coconut_union_Value(_coconut.union_base):  #39 (line in Coconut source)
    """
    data Value = VN Int | VS Bool String | Uninitialized
    -- VS's Bool is whether the string can be used as a number, if it looks
    --  like one
    """  #44 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VN], _coconut.typing.Type[VS], _coconut.typing.Type[Uninitialized]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('VN', 'VS', 'Uninitialized')  #39 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Value = _coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #39 (line in Coconut source)
class VN(_coconut_union_Value, _coconut.NamedTuple("VN", [("number", 'int')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('number',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        number: int  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #45 (line in Coconut source)
class VS(_coconut_union_Value, _coconut.NamedTuple("VS", [("numeric", 'bool'), ("text", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('numeric', 'text')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        numeric: bool  #46 (line in Coconut source)
        text: str  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numeric, text,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numeric', 'text'))  #46 (line in Coconut source)
class Uninitialized(_coconut_union_Value, _coconut.collections.namedtuple("Uninitialized", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)



if TYPE_CHECKING:  #39 (line in Coconut source)
    Value = VN | VS | Uninitialized  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (VN, VS, Uninitialized)  #39 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #39 (line in Coconut source)
    Value = _coconut_union_Value  #39 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    def _as_s(x: Value) -> str:  #50 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #50 (line in Coconut source)
            if _coconut.isinstance(x, VN) or _coconut.isinstance(x, VS) or _coconut.isinstance(x, Uninitialized):  #50 (line in Coconut source)
                pass  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                _coconut.match_must_be_total(x)  #50 (line in Coconut source)
        if _coconut.isinstance(x, VN):  #52 (line in Coconut source)
            n = x.number  #52 (line in Coconut source)
            return str(n)  #52 (line in Coconut source)
        if _coconut.isinstance(x, VS):  #53 (line in Coconut source)
            s = x.text  #53 (line in Coconut source)
            return s  #53 (line in Coconut source)
        if _coconut.isinstance(x, Uninitialized):  #54 (line in Coconut source)
            return ""  #54 (line in Coconut source)


        raise _coconut.NotImplementedError  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Value', "return": 'str'})  #50 (line in Coconut source)
    def _as_s(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, VN):  #52 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is VN and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, VN, 'VN', 1)  #52 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                n = _coconut_match_set_name_n  #52 (line in Coconut source)

                return str(n)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, VS):  #53 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is VS and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, VS, 'VS', 2)  #53 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_3[1]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                s = _coconut_match_set_name_s  #53 (line in Coconut source)

                return s  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Uninitialized):  #54 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Uninitialized and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, Uninitialized, 'Uninitialized', 0)  #54 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)

                return ""  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_s', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




def _is_int(s: str) -> bool:  #57 (line in Coconut source)
    return _re.fullmatch(r"\s*-?\d+\s*", s) is not None  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_int)  #57 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _as_n(x: Value) -> int:  #60 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #60 (line in Coconut source)
            if _coconut.isinstance(x, VN) or _coconut.isinstance(x, Uninitialized) or _coconut.isinstance(x, VS):  #60 (line in Coconut source)
                pass  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                _coconut.match_must_be_total(x)  #60 (line in Coconut source)
        if _coconut.isinstance(x, VN):  #62 (line in Coconut source)
            n = x.number  #62 (line in Coconut source)
            return n  #62 (line in Coconut source)
        if _coconut.isinstance(x, Uninitialized):  #63 (line in Coconut source)
            return 0  #63 (line in Coconut source)
        if _coconut.isinstance(x, VS) and _coconut.isinstance(x.numeric, _coconut.bool) and x.numeric is True:  #64 (line in Coconut source)
            _coconut_case_s_0 = x.text  #64 (line in Coconut source)
            if _is_int(_coconut_case_s_0):  #64 (line in Coconut source)
                return int(_coconut_case_s_0)  #64 (line in Coconut source)
        if _coconut.isinstance(x, VS) and _coconut.isinstance(x.numeric, _coconut.bool) and x.numeric is True:  #65 (line in Coconut source)
            _coconut_case_s_1 = _coconut_sentinel  #65 (line in Coconut source)
            return error(f"Not a number: {_coconut_case_s_1}")  #65 (line in Coconut source)
        if _coconut.isinstance(x, VS):  #66 (line in Coconut source)
            _coconut_case_s_2 = x.text  #66 (line in Coconut source)
            return error(f"String is not numeric: {_coconut_case_s_2}")  #66 (line in Coconut source)


        raise _coconut.NotImplementedError  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Value', "return": 'int'})  #60 (line in Coconut source)
    def _as_n(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, VN):  #62 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is VN and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, VN, 'VN', 1)  #62 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                n = _coconut_match_set_name_n  #62 (line in Coconut source)

                return n  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Uninitialized):  #63 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Uninitialized and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, Uninitialized, 'Uninitialized', 0)  #63 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)

                return 0  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, VS):  #64 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is VS and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, VS, 'VS', 2)  #64 (line in Coconut source)
                    if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[0] is True):  #64 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_11[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                s = _coconut_match_set_name_s  #64 (line in Coconut source)
                if _is_int(s):  #64 (line in Coconut source)

                    return int(s)  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_1 = False  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, VS):  #65 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is VS and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, VS, 'VS', 2)  #65 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] is True):  #65 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_13[1]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                s = _coconut_match_set_name_s  #65 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Not a number: {s}")  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, VS):  #66 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is VS and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, VS, 'VS', 2)  #66 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_15[1]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                s = _coconut_match_set_name_s  #66 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"String is not numeric: {s}")  #66 (line in Coconut source)



        if _coconut_match_check_1 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_n', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    def asB(x: Value) -> bool:  #69 (line in Coconut source)
        """
    asB :: Value -> M Bool
    """  #69 (line in Coconut source)

        if (_coconut.isinstance(x, VN) and x.number == 0 or _coconut.isinstance(x, VS) and x.text == ""):  #74 (line in Coconut source)
            return False  #74 (line in Coconut source)
        return True  #75 (line in Coconut source)


else:  #69 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Value', "return": 'bool'})  #69 (line in Coconut source)
    def asB(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    asB :: Value -> M Bool
    """  #69 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_2:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_2 = True  #74 (line in Coconut source)
            if _coconut_match_check_2:  #74 (line in Coconut source)
                _coconut_match_check_2 = False  #74 (line in Coconut source)
                if not _coconut_match_check_2:  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, VN):  #74 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is VN and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, VN, 'VN', 1)  #74 (line in Coconut source)
                        if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[0] == 0):  #74 (line in Coconut source)
                            _coconut_match_check_2 = True  #74 (line in Coconut source)

                if not _coconut_match_check_2:  #74 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, VS):  #74 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is VS and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, VS, 'VS', 2)  #74 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_19[1] == ""):  #74 (line in Coconut source)
                            _coconut_match_check_2 = True  #74 (line in Coconut source)

            if _coconut_match_check_2:  #74 (line in Coconut source)

                return False  #74 (line in Coconut source)

        if not _coconut_match_check_2:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_2 = True  #75 (line in Coconut source)
            if _coconut_match_check_2:  #75 (line in Coconut source)

                return True  #75 (line in Coconut source)



        if _coconut_match_check_2 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asB', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




def _from_b(x: bool) -> Value:  #78 (line in Coconut source)
    return VN(int(x))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_b)  #78 (line in Coconut source)


def eval_(e: Expr) -> (_coconut.typing.Callable[[Path], Value]):  #81 (line in Coconut source)
    """
    eval :: Expr -> M Value
    """  #84 (line in Coconut source)
    return lambda fields: _eval(fields, e)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval_)  #81 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _eval(fields: Path, e: Expr) -> Value:  #88 (line in Coconut source)
        """The value of an expression, given the fields, of which the first is the whole name."""  #88 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #88 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(IntLit, 1)[0] or IntLit) or _coconut.isinstance(e, _coconut.unhandled_data_type(StringLit, 1)[0] or StringLit) or _coconut.isinstance(e, _coconut.unhandled_data_type(NF, 0)[0] or NF) or _coconut.isinstance(e, _coconut.unhandled_data_type(Add, 2)[0] or Add) or _coconut.isinstance(e, _coconut.unhandled_data_type(Sub, 2)[0] or Sub) or _coconut.isinstance(e, _coconut.unhandled_data_type(Neg, 1)[0] or Neg) or _coconut.isinstance(e, _coconut.unhandled_data_type(Not, 1)[0] or Not) or _coconut.isinstance(e, _coconut.unhandled_data_type(And, 2)[0] or And) or _coconut.isinstance(e, _coconut.unhandled_data_type(Or, 2)[0] or Or) or _coconut.isinstance(e, _coconut.unhandled_data_type(LT, 2)[0] or LT) or _coconut.isinstance(e, _coconut.unhandled_data_type(LE, 2)[0] or LE) or _coconut.isinstance(e, _coconut.unhandled_data_type(GT, 2)[0] or GT) or _coconut.isinstance(e, _coconut.unhandled_data_type(GE, 2)[0] or GE) or _coconut.isinstance(e, _coconut.unhandled_data_type(EQ, 2)[0] or EQ) or _coconut.isinstance(e, _coconut.unhandled_data_type(NE, 2)[0] or NE) or _coconut.isinstance(e, _coconut.unhandled_data_type(Concat, 2)[0] or Concat) or _coconut.isinstance(e, _coconut.unhandled_data_type(If, 3)[0] or If) or _coconut.isinstance(e, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(e, _coconut.unhandled_data_type(ERE, 1)[0] or ERE) or _coconut.isinstance(e, _coconut.unhandled_data_type(Match, 2)[0] or Match) or _coconut.isinstance(e, _coconut.unhandled_data_type(NoMatch, 2)[0] or NoMatch) or _coconut.isinstance(e, _coconut.unhandled_data_type(ToUpperFn, 1)[0] or ToUpperFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(ToLowerFn, 1)[0] or ToLowerFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(LengthFn, 1)[0] or LengthFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(MatchFn, 2)[0] or MatchFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(SubstrFn, 3)[0] or SubstrFn):  #88 (line in Coconut source)
                pass  #88 (line in Coconut source)
            else:  #88 (line in Coconut source)
                _coconut.match_must_be_total(e)  #88 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, IntLit, 'IntLit', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, NF, 'NF', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Add, 'Add', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Sub, 'Sub', 2)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Neg, 'Neg', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Not, 'Not', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, And, 'And', 2)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Or, 'Or', 2)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, LT, 'LT', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, LE, 'LE', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, GT, 'GT', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, GE, 'GE', 2)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, EQ, 'EQ', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, NE, 'NE', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Concat, 'Concat', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, If, 'If', 3)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, ERE, 'ERE', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Match, 'Match', 2)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, NoMatch, 'NoMatch', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, ToUpperFn, 'ToUpperFn', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, ToLowerFn, 'ToLowerFn', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, LengthFn, 'LengthFn', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, LengthFn, 'LengthFn', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, MatchFn, 'MatchFn', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, SubstrFn, 'SubstrFn', 3)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut.isinstance(e, IntLit):  #91 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(IntLit)(e))[0]  #91 (line in Coconut source)
            return VN(n)  #91 (line in Coconut source)
        if _coconut.isinstance(e, StringLit):  #92 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(StringLit)(e))[0]  #92 (line in Coconut source)
            return VS(False, s)  #92 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NF, _coconut.typing.cast(NF, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #93 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_0):  #93 (line in Coconut source)
            return VN(len(fields) - 1)  #93 (line in Coconut source)
        if _coconut.isinstance(e, Add):  #94 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Add)(e))[0]  #94 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Add)(e))[1]  #94 (line in Coconut source)
            return _arithmetic(_add, fields, _coconut_case_x_0, _coconut_case_y_0)  #94 (line in Coconut source)
        if _coconut.isinstance(e, Sub):  #95 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Sub)(e))[0]  #95 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Sub)(e))[1]  #95 (line in Coconut source)
            return _arithmetic(_sub, fields, _coconut_case_x_1, _coconut_case_y_1)  #95 (line in Coconut source)
        if _coconut.isinstance(e, Neg):  #96 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Neg)(e))[0]  #96 (line in Coconut source)
            return VN(-_as_n(_eval(fields, _coconut_case_x_2)))  #96 (line in Coconut source)
        if _coconut.isinstance(e, Not):  #97 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Not)(e))[0]  #97 (line in Coconut source)
            return _from_b(not _holds(fields, _coconut_case_x_3))  #97 (line in Coconut source)
        if _coconut.isinstance(e, And):  #98 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(And)(e))[0]  #98 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(And)(e))[1]  #98 (line in Coconut source)
            return _from_b(_holds(fields, _coconut_case_x_4) and _holds(fields, _coconut_case_y_2))  #98 (line in Coconut source)
        if _coconut.isinstance(e, Or):  #99 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Or)(e))[0]  #99 (line in Coconut source)
            _coconut_case_y_3 = _coconut.data_fields_tuple(_coconut.fields_of(Or)(e))[1]  #99 (line in Coconut source)
            return _from_b(_holds(fields, _coconut_case_x_5) or _holds(fields, _coconut_case_y_3))  #99 (line in Coconut source)
        if _coconut.isinstance(e, LT):  #100 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(LT)(e))[0]  #100 (line in Coconut source)
            _coconut_case_y_4 = _coconut.data_fields_tuple(_coconut.fields_of(LT)(e))[1]  #100 (line in Coconut source)
            return _comparison((_coconut.operator.lt), fields, _coconut_case_x_6, _coconut_case_y_4)  #100 (line in Coconut source)
        if _coconut.isinstance(e, LE):  #101 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(LE)(e))[0]  #101 (line in Coconut source)
            _coconut_case_y_5 = _coconut.data_fields_tuple(_coconut.fields_of(LE)(e))[1]  #101 (line in Coconut source)
            return _comparison((_coconut.operator.le), fields, _coconut_case_x_7, _coconut_case_y_5)  #101 (line in Coconut source)
        if _coconut.isinstance(e, GT):  #102 (line in Coconut source)
            _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(GT)(e))[0]  #102 (line in Coconut source)
            _coconut_case_y_6 = _coconut.data_fields_tuple(_coconut.fields_of(GT)(e))[1]  #102 (line in Coconut source)
            return _comparison((_coconut.operator.gt), fields, _coconut_case_x_8, _coconut_case_y_6)  #102 (line in Coconut source)
        if _coconut.isinstance(e, GE):  #103 (line in Coconut source)
            _coconut_case_x_9 = _coconut.data_fields_tuple(_coconut.fields_of(GE)(e))[0]  #103 (line in Coconut source)
            _coconut_case_y_7 = _coconut.data_fields_tuple(_coconut.fields_of(GE)(e))[1]  #103 (line in Coconut source)
            return _comparison((_coconut.operator.ge), fields, _coconut_case_x_9, _coconut_case_y_7)  #103 (line in Coconut source)
        if _coconut.isinstance(e, EQ):  #104 (line in Coconut source)
            _coconut_case_x_10 = _coconut.data_fields_tuple(_coconut.fields_of(EQ)(e))[0]  #104 (line in Coconut source)
            _coconut_case_y_8 = _coconut.data_fields_tuple(_coconut.fields_of(EQ)(e))[1]  #104 (line in Coconut source)
            return _comparison((_coconut.operator.eq), fields, _coconut_case_x_10, _coconut_case_y_8)  #104 (line in Coconut source)
        if _coconut.isinstance(e, NE):  #105 (line in Coconut source)
            _coconut_case_x_11 = _coconut.data_fields_tuple(_coconut.fields_of(NE)(e))[0]  #105 (line in Coconut source)
            _coconut_case_y_9 = _coconut.data_fields_tuple(_coconut.fields_of(NE)(e))[1]  #105 (line in Coconut source)
            return _comparison((_coconut.operator.ne), fields, _coconut_case_x_11, _coconut_case_y_9)  #105 (line in Coconut source)
        if _coconut.isinstance(e, Concat):  #106 (line in Coconut source)
            _coconut_case_x_12 = _coconut.data_fields_tuple(_coconut.fields_of(Concat)(e))[0]  #106 (line in Coconut source)
            _coconut_case_y_10 = _coconut.data_fields_tuple(_coconut.fields_of(Concat)(e))[1]  #106 (line in Coconut source)
            return VS(False, _text(fields, _coconut_case_x_12) + _text(fields, _coconut_case_y_10))  #106 (line in Coconut source)
        if _coconut.isinstance(e, If):  #107 (line in Coconut source)
            cond = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[0]  #107 (line in Coconut source)
            _coconut_case_x_13 = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[1]  #107 (line in Coconut source)
            _coconut_case_y_11 = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[2]  #107 (line in Coconut source)
            return _eval(fields, _coconut_case_x_13 if _holds(fields, cond) else _coconut_case_y_11)  #107 (line in Coconut source)
        if _coconut.isinstance(e, Field):  #108 (line in Coconut source)
            _coconut_case_x_14 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[0]  #108 (line in Coconut source)
            return _field(fields, _as_n(_eval(fields, _coconut_case_x_14)))  #108 (line in Coconut source)
        if _coconut.isinstance(e, ERE):  #109 (line in Coconut source)
            _coconut_case_pattern_0 = _coconut.data_fields_tuple(_coconut.fields_of(ERE)(e))[0]  #109 (line in Coconut source)
            return _from_b(_coconut_case_pattern_0 in fields[0])  #109 (line in Coconut source)
        if _coconut.isinstance(e, Match):  #110 (line in Coconut source)
            _coconut_case_x_15 = _coconut.data_fields_tuple(_coconut.fields_of(Match)(e))[0]  #110 (line in Coconut source)
            _coconut_case_pattern_1 = _coconut.data_fields_tuple(_coconut.fields_of(Match)(e))[1]  #110 (line in Coconut source)
            return _from_b(_coconut_case_pattern_1 in _text(fields, _coconut_case_x_15))  #110 (line in Coconut source)
        if _coconut.isinstance(e, NoMatch):  #111 (line in Coconut source)
            _coconut_case_x_16 = _coconut.data_fields_tuple(_coconut.fields_of(NoMatch)(e))[0]  #111 (line in Coconut source)
            _coconut_case_pattern_2 = _coconut.data_fields_tuple(_coconut.fields_of(NoMatch)(e))[1]  #111 (line in Coconut source)
            return _from_b(_coconut_case_pattern_2 not in _text(fields, _coconut_case_x_16))  #111 (line in Coconut source)
        if _coconut.isinstance(e, ToUpperFn):  #112 (line in Coconut source)
            _coconut_case_x_17 = _coconut.data_fields_tuple(_coconut.fields_of(ToUpperFn)(e))[0]  #112 (line in Coconut source)
            return VS(True, _text(fields, _coconut_case_x_17).upper())  #112 (line in Coconut source)
        if _coconut.isinstance(e, ToLowerFn):  #113 (line in Coconut source)
            _coconut_case_x_18 = _coconut.data_fields_tuple(_coconut.fields_of(ToLowerFn)(e))[0]  #113 (line in Coconut source)
            return VS(True, _text(fields, _coconut_case_x_18).lower())  #113 (line in Coconut source)
        if _coconut.isinstance(e, LengthFn) and _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(LengthFn)(e))[0]  #114 (line in Coconut source)
            assert _coconut_case_item_0 is None  #114 (line in Coconut source)
            return VN(len(fields[0]))  #114 (line in Coconut source)
        if _coconut.isinstance(e, LengthFn):  #115 (line in Coconut source)
            _coconut_case_x_19 = _coconut_sentinel  #115 (line in Coconut source)
            return VN(len(_text(fields, _coconut_case_x_19)))  #115 (line in Coconut source)
        if _coconut.isinstance(e, MatchFn):  #116 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_case_pattern_3 = _coconut.data_fields_tuple(_coconut.fields_of(MatchFn)(e))[1]  #116 (line in Coconut source)
            return VN(_text(fields, _coconut_case_x_20).find(_coconut_case_pattern_3) + 1)  #116 (line in Coconut source)
        if _coconut.isinstance(e, SubstrFn):  #117 (line in Coconut source)
            _coconut_case_x_21 = _coconut_sentinel  #117 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(SubstrFn)(e))[1]  #117 (line in Coconut source)
            length = _coconut.data_fields_tuple(_coconut.fields_of(SubstrFn)(e))[2]  #117 (line in Coconut source)
            rest = _text(fields, _coconut_case_x_21)[max(_as_n(_eval(fields, start)) - 1, 0):]  #118 (line in Coconut source)
            return VS(  #119 (line in Coconut source)
                True,  #120 (line in Coconut source)
                rest if length is None else rest[:max(_as_n(_eval(fields, length)), 0)])  #121 (line in Coconut source)


        raise _coconut.NotImplementedError  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('2 fields, e', {"fields": 'Path', "e": 'Expr', "return": 'Value'})  #88 (line in Coconut source)
    def _eval(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """The value of an expression, given the fields, of which the first is the whole name."""  #88 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #88 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #88 (line in Coconut source)
        while True:  #88 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #88 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
            if not _coconut_match_check_3:  #91 (line in Coconut source)
                if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, IntLit):  #91 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, IntLit, 'IntLit', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #91 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_21[0]  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_3 = True  #91 (line in Coconut source)
                if _coconut_match_check_3:  #91 (line in Coconut source)
                    n = _coconut_match_set_name_n  #91 (line in Coconut source)

                    return VN(n)  #91 (line in Coconut source)

            if not _coconut_match_check_3:  #92 (line in Coconut source)
                if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, StringLit):  #92 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #92 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_23[0]  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_3 = True  #92 (line in Coconut source)
                if _coconut_match_check_3:  #92 (line in Coconut source)
                    s = _coconut_match_set_name_s  #92 (line in Coconut source)

                    return VS(False, s)  #92 (line in Coconut source)

            if not _coconut_match_check_3:  #93 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, NF):  #93 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, NF, 'NF', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_3 = True  #93 (line in Coconut source)
                if _coconut_match_check_3:  #93 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #93 (line in Coconut source)

                    return VN(len(fields) - 1)  #93 (line in Coconut source)

            if not _coconut_match_check_3:  #94 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Add):  #94 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Add, 'Add', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_27[0]  #94 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_27[1]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_3 = True  #94 (line in Coconut source)
                if _coconut_match_check_3:  #94 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                    y = _coconut_match_set_name_y  #94 (line in Coconut source)

                    return _coconut_tail_call_of(_arithmetic)(_add, fields, x, y)  #94 (line in Coconut source)

            if not _coconut_match_check_3:  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Sub):  #95 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Sub, 'Sub', 2)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_29[0]  #95 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_29[1]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_3 = True  #95 (line in Coconut source)
                if _coconut_match_check_3:  #95 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)
                    y = _coconut_match_set_name_y  #95 (line in Coconut source)

                    return _coconut_tail_call_of(_arithmetic)(_sub, fields, x, y)  #95 (line in Coconut source)

            if not _coconut_match_check_3:  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #96 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Neg):  #96 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Neg, 'Neg', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #96 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_3 = True  #96 (line in Coconut source)
                if _coconut_match_check_3:  #96 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #96 (line in Coconut source)
                    x = _coconut_match_set_name_x  #96 (line in Coconut source)

                    return VN(-_as_n(_eval(fields, x)))  #96 (line in Coconut source)

            if not _coconut_match_check_3:  #97 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #97 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Not):  #97 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Not, 'Not', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #97 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_33[0]  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_3 = True  #97 (line in Coconut source)
                if _coconut_match_check_3:  #97 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #97 (line in Coconut source)
                    x = _coconut_match_set_name_x  #97 (line in Coconut source)

                    return _coconut_tail_call_of(_from_b)(not _holds(fields, x))  #97 (line in Coconut source)

            if not _coconut_match_check_3:  #98 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #98 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #98 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, And):  #98 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, And, 'And', 2)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #98 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_35[0]  #98 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_35[1]  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_3 = True  #98 (line in Coconut source)
                if _coconut_match_check_3:  #98 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
                    y = _coconut_match_set_name_y  #98 (line in Coconut source)

                    return _coconut_tail_call_of(_from_b)(_holds(fields, x) and _holds(fields, y))  #98 (line in Coconut source)

            if not _coconut_match_check_3:  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #99 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Or):  #99 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Or, 'Or', 2)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #99 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #99 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_37[1]  #99 (line in Coconut source)
                            if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                _coconut_match_check_3 = True  #99 (line in Coconut source)
                if _coconut_match_check_3:  #99 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #99 (line in Coconut source)
                    x = _coconut_match_set_name_x  #99 (line in Coconut source)
                    y = _coconut_match_set_name_y  #99 (line in Coconut source)

                    return _coconut_tail_call_of(_from_b)(_holds(fields, x) or _holds(fields, y))  #99 (line in Coconut source)

            if not _coconut_match_check_3:  #100 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #100 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1]  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, LT):  #100 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, LT, 'LT', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #100 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_39[1]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_3 = True  #100 (line in Coconut source)
                if _coconut_match_check_3:  #100 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #100 (line in Coconut source)
                    x = _coconut_match_set_name_x  #100 (line in Coconut source)
                    y = _coconut_match_set_name_y  #100 (line in Coconut source)

                    return _coconut_tail_call_of(_comparison)((_coconut.operator.lt), fields, x, y)  #100 (line in Coconut source)

            if not _coconut_match_check_3:  #101 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #101 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1]  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, LE):  #101 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, LE, 'LE', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #101 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_41[0]  #101 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_41[1]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_3 = True  #101 (line in Coconut source)
                if _coconut_match_check_3:  #101 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #101 (line in Coconut source)
                    x = _coconut_match_set_name_x  #101 (line in Coconut source)
                    y = _coconut_match_set_name_y  #101 (line in Coconut source)

                    return _coconut_tail_call_of(_comparison)((_coconut.operator.le), fields, x, y)  #101 (line in Coconut source)

            if not _coconut_match_check_3:  #102 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #102 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1]  #102 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, GT):  #102 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, GT, 'GT', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #102 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_43[0]  #102 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_43[1]  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_3 = True  #102 (line in Coconut source)
                if _coconut_match_check_3:  #102 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #102 (line in Coconut source)
                    x = _coconut_match_set_name_x  #102 (line in Coconut source)
                    y = _coconut_match_set_name_y  #102 (line in Coconut source)

                    return _coconut_tail_call_of(_comparison)((_coconut.operator.gt), fields, x, y)  #102 (line in Coconut source)

            if not _coconut_match_check_3:  #103 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #103 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #103 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, GE):  #103 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, GE, 'GE', 2)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #103 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_45[0]  #103 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_45[1]  #103 (line in Coconut source)
                            if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                _coconut_match_check_3 = True  #103 (line in Coconut source)
                if _coconut_match_check_3:  #103 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #103 (line in Coconut source)
                    x = _coconut_match_set_name_x  #103 (line in Coconut source)
                    y = _coconut_match_set_name_y  #103 (line in Coconut source)

                    return _coconut_tail_call_of(_comparison)((_coconut.operator.ge), fields, x, y)  #103 (line in Coconut source)

            if not _coconut_match_check_3:  #104 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #104 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1]  #104 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, EQ):  #104 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, EQ, 'EQ', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #104 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_47[0]  #104 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_47[1]  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_3 = True  #104 (line in Coconut source)
                if _coconut_match_check_3:  #104 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #104 (line in Coconut source)
                    x = _coconut_match_set_name_x  #104 (line in Coconut source)
                    y = _coconut_match_set_name_y  #104 (line in Coconut source)

                    return _coconut_tail_call_of(_comparison)((_coconut.operator.eq), fields, x, y)  #104 (line in Coconut source)

            if not _coconut_match_check_3:  #105 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #105 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1]  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, NE):  #105 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, NE, 'NE', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_49[0]  #105 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_49[1]  #105 (line in Coconut source)
                            if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                _coconut_match_check_3 = True  #105 (line in Coconut source)
                if _coconut_match_check_3:  #105 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #105 (line in Coconut source)
                    x = _coconut_match_set_name_x  #105 (line in Coconut source)
                    y = _coconut_match_set_name_y  #105 (line in Coconut source)

                    return _coconut_tail_call_of(_comparison)((_coconut.operator.ne), fields, x, y)  #105 (line in Coconut source)

            if not _coconut_match_check_3:  #106 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #106 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1]  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, Concat):  #106 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Concat, 'Concat', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_51[0]  #106 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_51[1]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_3 = True  #106 (line in Coconut source)
                if _coconut_match_check_3:  #106 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #106 (line in Coconut source)
                    x = _coconut_match_set_name_x  #106 (line in Coconut source)
                    y = _coconut_match_set_name_y  #106 (line in Coconut source)

                    return VS(False, _text(fields, x) + _text(fields, y))  #106 (line in Coconut source)

            if not _coconut_match_check_3:  #107 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #107 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1]  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, If):  #107 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, If, 'If', 3)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_cond = _coconut_match_temp_53[0]  #107 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_53[1]  #107 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_53[2]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_3 = True  #107 (line in Coconut source)
                if _coconut_match_check_3:  #107 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #107 (line in Coconut source)
                    cond = _coconut_match_set_name_cond  #107 (line in Coconut source)
                    x = _coconut_match_set_name_x  #107 (line in Coconut source)
                    y = _coconut_match_set_name_y  #107 (line in Coconut source)

                    try:  #107 (line in Coconut source)
                        _coconut_tre_check_0 = _eval is _coconut_recursive_func_0  #107 (line in Coconut source)
                    except _coconut.NameError:  #107 (line in Coconut source)
                        _coconut_tre_check_0 = False  #107 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #107 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fields, x if _holds(fields, cond) else y)  #107 (line in Coconut source)
                        continue  #107 (line in Coconut source)
                    else:  #107 (line in Coconut source)
                        return _coconut_tail_call_of(_eval)(fields, x if _holds(fields, cond) else y)  #107 (line in Coconut source)


            if not _coconut_match_check_3:  #108 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #108 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Field):  #108 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Field, 'Field', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #108 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_55[0]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_3 = True  #108 (line in Coconut source)
                if _coconut_match_check_3:  #108 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #108 (line in Coconut source)
                    x = _coconut_match_set_name_x  #108 (line in Coconut source)

                    return _coconut_tail_call_of(_field)(fields, _as_n(_eval(fields, x)))  #108 (line in Coconut source)

            if not _coconut_match_check_3:  #109 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #109 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1]  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, ERE):  #109 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, ERE, 'ERE', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #109 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_57[0]  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_3 = True  #109 (line in Coconut source)
                if _coconut_match_check_3:  #109 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #109 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #109 (line in Coconut source)

                    return _coconut_tail_call_of(_from_b)(pattern in fields[0])  #109 (line in Coconut source)

            if not _coconut_match_check_3:  #110 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #110 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1]  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, Match):  #110 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Match, 'Match', 2)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #110 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_59[0]  #110 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_59[1]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_3 = True  #110 (line in Coconut source)
                if _coconut_match_check_3:  #110 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #110 (line in Coconut source)

                    return _coconut_tail_call_of(_from_b)(pattern in _text(fields, x))  #110 (line in Coconut source)

            if not _coconut_match_check_3:  #111 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #111 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, NoMatch):  #111 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, NoMatch, 'NoMatch', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #111 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_61[0]  #111 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_61[1]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_3 = True  #111 (line in Coconut source)
                if _coconut_match_check_3:  #111 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #111 (line in Coconut source)

                    return _coconut_tail_call_of(_from_b)(pattern not in _text(fields, x))  #111 (line in Coconut source)

            if not _coconut_match_check_3:  #112 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #112 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1]  #112 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, ToUpperFn):  #112 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, ToUpperFn, 'ToUpperFn', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #112 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_63[0]  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_3 = True  #112 (line in Coconut source)
                if _coconut_match_check_3:  #112 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #112 (line in Coconut source)
                    x = _coconut_match_set_name_x  #112 (line in Coconut source)

                    return VS(True, _text(fields, x).upper())  #112 (line in Coconut source)

            if not _coconut_match_check_3:  #113 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #113 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, ToLowerFn):  #113 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, ToLowerFn, 'ToLowerFn', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_65[0]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_3 = True  #113 (line in Coconut source)
                if _coconut_match_check_3:  #113 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)

                    return VS(True, _text(fields, x).lower())  #113 (line in Coconut source)

            if not _coconut_match_check_3:  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[1]  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, LengthFn):  #114 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, LengthFn, 'LengthFn', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                        if (_coconut_match_temp_67 is not None) and (_coconut_match_temp_67[0] is None):  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_3 = True  #114 (line in Coconut source)
                if _coconut_match_check_3:  #114 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #114 (line in Coconut source)

                    return VN(len(fields[0]))  #114 (line in Coconut source)

            if not _coconut_match_check_3:  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, LengthFn):  #115 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, LengthFn, 'LengthFn', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_69[0]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_3 = True  #115 (line in Coconut source)
                if _coconut_match_check_3:  #115 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)

                    return VN(len(_text(fields, x)))  #115 (line in Coconut source)

            if not _coconut_match_check_3:  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, MatchFn):  #116 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, MatchFn, 'MatchFn', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_71[0]  #116 (line in Coconut source)
                            _coconut_match_set_name_pattern = _coconut_match_temp_71[1]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_3 = True  #116 (line in Coconut source)
                if _coconut_match_check_3:  #116 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)
                    pattern = _coconut_match_set_name_pattern  #116 (line in Coconut source)

                    return VN(_text(fields, x).find(pattern) + 1)  #116 (line in Coconut source)

            if not _coconut_match_check_3:  #117 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_args[0]  #117 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[1]  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, SubstrFn):  #117 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, SubstrFn, 'SubstrFn', 3)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_73[0]  #117 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_73[1]  #117 (line in Coconut source)
                            _coconut_match_set_name_length = _coconut_match_temp_73[2]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_3 = True  #117 (line in Coconut source)
                if _coconut_match_check_3:  #117 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)
                    start = _coconut_match_set_name_start  #117 (line in Coconut source)
                    length = _coconut_match_set_name_length  #117 (line in Coconut source)

                    rest = _text(fields, x)[max(_as_n(_eval(fields, start)) - 1, 0):]  #118 (line in Coconut source)
                    return VS(  #119 (line in Coconut source)
                        True,  #120 (line in Coconut source)
                        rest if length is None else rest[:max(_as_n(_eval(fields, length)), 0)])  #121 (line in Coconut source)



            if _coconut_match_check_3 is False:  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _eval', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
            return None  #88 (line in Coconut source)

    _coconut_recursive_func_0 = _eval  #88 (line in Coconut source)



def _field(fields: Path, n: int) -> Value:  #125 (line in Coconut source)
    return VS(True, fields[n]) if 0 <= n < len(fields) else Uninitialized()  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #125 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _text(fields: Path, e: Expr) -> str:  #129 (line in Coconut source)
    return _coconut_tail_call_of(_as_s)(_eval(fields, e))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _holds(fields: Path, e: Expr) -> bool:  #132 (line in Coconut source)
    return _coconut_tail_call_of(asB)(_eval(fields, e))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #132 (line in Coconut source)


def _arithmetic(op: _coconut.typing.Callable[[int, int], int], fields: Path, x: Expr, y: Expr) -> Value:  #135 (line in Coconut source)
    return VN(op(_as_n(_eval(fields, x)), _as_n(_eval(fields, y))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic)  #135 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def _is_numeric(x: Value) -> bool:  #139 (line in Coconut source)
        """Whether a value can be compared with a number as a number."""  #139 (line in Coconut source)

        if _coconut.isinstance(x, VS):  #142 (line in Coconut source)
            numeric = x.numeric  #142 (line in Coconut source)
            s = x.text  #142 (line in Coconut source)
            return numeric and _is_int(s)  #142 (line in Coconut source)
        return True  #143 (line in Coconut source)


else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Value', "return": 'bool'})  #139 (line in Coconut source)
    def _is_numeric(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """Whether a value can be compared with a number as a number."""  #139 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_4:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, VS):  #142 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is VS and _coconut.len(_coconut_match_temp_74) == 2 else _coconut_match_data_fields(_coconut_match_temp_74, VS, 'VS', 2)  #142 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_numeric = _coconut_match_temp_75[0]  #142 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_75[1]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_4 = True  #142 (line in Coconut source)
            if _coconut_match_check_4:  #142 (line in Coconut source)
                numeric = _coconut_match_set_name_numeric  #142 (line in Coconut source)
                s = _coconut_match_set_name_s  #142 (line in Coconut source)

                if not numeric:  #142 (line in Coconut source)
                    return numeric  #142 (line in Coconut source)
                return _coconut_tail_call_of(_is_int)(s)  #142 (line in Coconut source)

        if not _coconut_match_check_4:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_4 = True  #143 (line in Coconut source)
            if _coconut_match_check_4:  #143 (line in Coconut source)

                return True  #143 (line in Coconut source)



        if _coconut_match_check_4 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_numeric', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




@_coconut_tco  #146 (line in Coconut source)
def _comparison(op: _coconut.typing.Callable[[T.Any, T.Any], bool], fields: Path, x: Expr, y: Expr) -> Value:  #146 (line in Coconut source)
    _coconut_where_a_0 = _eval(fields, x)  #148 (line in Coconut source)
    _coconut_where_b_0 = _eval(fields, y)  #149 (line in Coconut source)
    _coconut_where_as_numbers_0 = ((isinstance)(_coconut_where_a_0, VN) and _is_numeric(_coconut_where_b_0)) or (  #150 (line in Coconut source)
        (isinstance)(_coconut_where_b_0, VN) and _is_numeric(_coconut_where_a_0))  #151 (line in Coconut source)


    return _coconut_tail_call_of(_from_b)(op(_as_n(_coconut_where_a_0), _as_n(_coconut_where_b_0)) if _coconut_where_as_numbers_0 else op(_as_s(_coconut_where_a_0), _as_s(_coconut_where_b_0)))  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparison)  #146 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def withFields(fields: Path, action: _coconut.typing.Callable[[Path], _coconut_typevar_A_0]) -> Either[str, _coconut_typevar_A_0]:  #155 (line in Coconut source)
    """
    withFields :: Seq String -> M a -> Either String a
    """  #158 (line in Coconut source)
    _coconut_case_match_to_0 = safe_call(action, [".".join(fields), *fields])  #159 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #160 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
        x = _coconut_sentinel  #160 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #160 (line in Coconut source)
        _coconut_match_temp_76 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        if (_coconut_match_temp_76 is not None) and (_coconut_match_temp_76[1] is None):  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_76[0]  #160 (line in Coconut source)
            _coconut_case_match_check_0 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_0:  #160 (line in Coconut source)
        x = _coconut_match_set_name_x  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(_coconut_typevar_A_0, x))  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #161 (line in Coconut source)
            e = _coconut_sentinel  #161 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #161 (line in Coconut source)
            _coconut_match_temp_77 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #161 (line in Coconut source)
            if _coconut_match_temp_77 is not None:  #161 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_77[1]  #161 (line in Coconut source)
                _coconut_case_match_check_0 = True  #161 (line in Coconut source)
        if _coconut_case_match_check_0:  #161 (line in Coconut source)
            e = _coconut_match_set_name_e  #161 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
            return _coconut_tail_call_of(Left)(str(e))  #161 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Expected, 2)[0] or Expected):  #159 (line in Coconut source)
                _coconut.match_already_handled()  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #159 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #159 (line in Coconut source)

    raise _coconut_MatchError('match safe_call(action, [".".join(fields), *fields]):', _coconut_case_match_to_0)  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFields)  #155 (line in Coconut source)


__all__ = [  #164 (line in Coconut source)
    "Value",  #165 (line in Coconut source)
    "asB",  #166 (line in Coconut source)
    "eval_",  #167 (line in Coconut source)
    "withFields"]  #168 (line in Coconut source)
