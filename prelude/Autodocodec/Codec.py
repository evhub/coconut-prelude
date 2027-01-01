#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1835d65

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Autodocodec/Codec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Autodocodec.Codec: codecs, which say how a type is written as JSON, how it's
read, and what its schema is. Autodocodec has the overview.

Where Haskell has a second version of a function with a prime for when there's
no documentation, the documentation is an argument here that can be left out.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.enum import enumFromTo  #13 (line in Coconut source)
from prelude.base.enum import maxBound  #13 (line in Coconut source)
from prelude.base.enum import minBound  #13 (line in Coconut source)
from prelude.base.foldable import toList  #14 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.show import showParen  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.show import ShowS  #15 (line in Coconut source)
from prelude.base.show import showString  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #17 (line in Coconut source)
from prelude.Control.Monad.State import modify  #17 (line in Coconut source)
from prelude.Control.Monad.State import State  #17 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #18 (line in Coconut source)
from prelude.Data.Aeson import String  #18 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #18 (line in Coconut source)
from prelude.Data.Aeson import Value  #18 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #19 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #20 (line in Coconut source)
from prelude.Data.Scientific import floatingOrInteger  #20 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #21 (line in Coconut source)
from prelude.typevars import TypeForm  #22 (line in Coconut source)

# What limits strings and numbers:


@deriving(Ord, Read)  #27 (line in Coconut source)
class StringBounds(_coconut.NamedTuple("StringBounds", [("minLength", '_coconut.typing.Optional[int]'), ("maxLength", '_coconut.typing.Optional[int]')])):  #28 (line in Coconut source)
    """
    data StringBounds = StringBounds {stringBoundsMinLength :: Maybe Natural, stringBoundsMaxLength :: Maybe Natural}
    -- both inclusive
    """  #32 (line in Coconut source)


    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('minLength', 'maxLength')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        minLength: _coconut.typing.Optional[int]  #28 (line in Coconut source)
        maxLength: _coconut.typing.Optional[int]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minLength, maxLength,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    def __new__(cls, minLength: _coconut.typing.Optional[int]=None, maxLength: _coconut.typing.Optional[int]=None):  #28 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (minLength, maxLength))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #28 (line in Coconut source)
        _field_defaults = {"minLength": __new__.__defaults__[0], "maxLength": __new__.__defaults__[1]}  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minLength', 'maxLength'))  #28 (line in Coconut source)

emptyStringBounds = StringBounds()  #35 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def checkStringBounds(bounds: StringBounds, s: str) -> Either[str, str]:  #38 (line in Coconut source)
        """
    checkStringBounds :: StringBounds -> Text -> Either String Text
    """  #38 (line in Coconut source)

        if _coconut.isinstance(bounds, StringBounds):  #43 (line in Coconut source)
            lo = bounds.minLength  #43 (line in Coconut source)
            if lo is not None and len(s) < lo:  #43 (line in Coconut source)
                return Left(  #43 (line in Coconut source)
                    f"String {show(s)} is shorter than the lower bound {lo}")  #44 (line in Coconut source)
        if _coconut.isinstance(bounds, StringBounds):  #46 (line in Coconut source)
            hi = bounds.maxLength  #46 (line in Coconut source)
            if hi is not None and len(s) > hi:  #46 (line in Coconut source)
                return Left(  #46 (line in Coconut source)
                    f"String {show(s)} is longer than the upper bound {hi}")  #47 (line in Coconut source)
        return Right(s)  #49 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    @_coconut_match_params('1 bounds, s', {"bounds": 'StringBounds', "s": 'str', "return": 'Either[str, str]'})  #38 (line in Coconut source)
    def checkStringBounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    checkStringBounds :: StringBounds -> Text -> Either String Text
    """  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StringBounds if TYPE_CHECKING or _coconut_type(StringBounds) is _coconut_type else _coconut_checkable(StringBounds)):  #43 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, StringBounds, 'StringBounds', 2)  #43 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1  #43 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_2[0]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #43 (line in Coconut source)
                s = _coconut_match_set_name_s  #43 (line in Coconut source)
                if lo is not None and len(s) < lo:  #43 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #43 (line in Coconut source)
                        f"String {show(s)} is shorter than the lower bound {lo}")  #44 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut_match_check_0 = False  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, StringBounds if TYPE_CHECKING or _coconut_type(StringBounds) is _coconut_type else _coconut_checkable(StringBounds)):  #46 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, StringBounds, 'StringBounds', 2)  #46 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_4  #46 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #46 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_5[1]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #46 (line in Coconut source)
                s = _coconut_match_set_name_s  #46 (line in Coconut source)
                if hi is not None and len(s) > hi:  #46 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #46 (line in Coconut source)
                        f"String {show(s)} is longer than the upper bound {hi}")  #47 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_0 = False  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #49 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_6  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                s = _coconut_match_set_name_s  #49 (line in Coconut source)

                return _coconut_tail_call_of(Right)(s)  #49 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def checkStringBounds', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields_Bounds(_coconut.typing.Tuple['_coconut.typing.Optional[_coconut_typevar_A_0]', '_coconut.typing.Optional[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
        __match_args__ = ('lower', 'upper')  #53 (line in Coconut source)
        def __new__(cls, lower: '_coconut.typing.Optional[_coconut_typevar_A_0]', upper: '_coconut.typing.Optional[_coconut_typevar_A_0]'):  #53 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def lower(self) -> '_coconut.typing.Optional[_coconut_typevar_A_0]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def upper(self) -> '_coconut.typing.Optional[_coconut_typevar_A_0]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields_Bounds(_coconut.NamedTuple("Bounds", [("lower", '_coconut.typing.Optional[_coconut_typevar_A_0]'), ("upper", '_coconut.typing.Optional[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
@deriving(Ord, Read)  #52 (line in Coconut source)
class Bounds(_coconut_data_fields_Bounds[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
    """
    data Bounds a = Bounds {boundsLower :: Maybe a, boundsUpper :: Maybe a}
    -- both inclusive
    """  #57 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        lower: _coconut.typing.Optional[_coconut_typevar_A_0]  #53 (line in Coconut source)
        upper: _coconut.typing.Optional[_coconut_typevar_A_0]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls, lower: _coconut.typing.Optional[_coconut_typevar_A_0]=None, upper: _coconut.typing.Optional[_coconut_typevar_A_0]=None):  #53 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (lower, upper))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #53 (line in Coconut source)
        _field_defaults = {"lower": __new__.__defaults__[0], "upper": __new__.__defaults__[1]}  #53 (line in Coconut source)

    @_coconut_tco  #59 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Bounds[_coconut_typevar_B_0]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(Bounds)(  #59 (line in Coconut source)
            None if self.lower is None else func(self.lower),  #60 (line in Coconut source)
            None if self.upper is None else func(self.upper))  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #59 (line in Coconut source)

emptyBounds: Bounds[T.Any] = Bounds()  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def boundedBounds(tp: type[_coconut_typevar_A_1]) -> Bounds[_coconut_typevar_A_1]:  #68 (line in Coconut source)
    """
    boundedBounds :: Bounded a => Bounds a
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(Bounds)(minBound(tp), maxBound(tp))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundedBounds)  #68 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def checkBounds(bounds: Bounds[T.Any], n: _coconut_typevar_A_2) -> Either[str, _coconut_typevar_A_2]:  #75 (line in Coconut source)
        """
    checkBounds :: (Show a, Ord a) => Bounds a -> a -> Either String a
    """  #75 (line in Coconut source)

        _coconut_case_item_0 = bounds  #80 (line in Coconut source)
        if _coconut.bool():  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Bounds)  #80 (line in Coconut source)
            lo = _coconut_case_item_0.lower  #80 (line in Coconut source)
            if lo is not None and n < lo:  #80 (line in Coconut source)
                return Left(  #80 (line in Coconut source)
                    f"Number {show(n)} is smaller than the lower bound {show(lo)}")  #81 (line in Coconut source)
        _coconut_case_item_1 = bounds  #83 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Bounds)  #83 (line in Coconut source)
            hi = _coconut_case_item_1.upper  #83 (line in Coconut source)
            if hi is not None and n > hi:  #83 (line in Coconut source)
                return Left(  #83 (line in Coconut source)
                    f"Number {show(n)} is bigger than the upper bound {show(hi)}")  #84 (line in Coconut source)
        return Right(n)  #86 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('1 bounds, n', {"bounds": 'Bounds[T.Any]'})  #75 (line in Coconut source)
    def checkBounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """
    checkBounds :: (Show a, Ord a) => Bounds a -> a -> Either String a
    """  #75 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_1:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Bounds if TYPE_CHECKING or _coconut_type(Bounds) is _coconut_type else _coconut_checkable(Bounds)):  #80 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, Bounds, 'Bounds', 2)  #80 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_8  #80 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_9[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #80 (line in Coconut source)
                n = _coconut_match_set_name_n  #80 (line in Coconut source)
                if lo is not None and n < lo:  #80 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #80 (line in Coconut source)
                        f"Number {show(n)} is smaller than the lower bound {show(lo)}")  #81 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut_match_check_1 = False  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Bounds if TYPE_CHECKING or _coconut_type(Bounds) is _coconut_type else _coconut_checkable(Bounds)):  #83 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, Bounds, 'Bounds', 2)  #83 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_11  #83 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_12[1]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #83 (line in Coconut source)
                n = _coconut_match_set_name_n  #83 (line in Coconut source)
                if hi is not None and n > hi:  #83 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #83 (line in Coconut source)
                        f"Number {show(n)} is bigger than the upper bound {show(hi)}")  #84 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_1 = False  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #86 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_13  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                n = _coconut_match_set_name_n  #86 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #86 (line in Coconut source)



        if _coconut_match_check_1 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def checkBounds[A]', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




class _coconut_union_IntegerSymbolic(_coconut.union_base):  #89 (line in Coconut source)
    """
    data IntegerSymbolic = Zero | PowerOf2 Word8 | PowerOf2MinusOne Word8 | ...
    -- a number, said in the shortest way
    """  #93 (line in Coconut source)

    __slots__ = ()  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Zero], _coconut.typing.Type[PowerOf2], _coconut.typing.Type[PowerOf2MinusOne], _coconut.typing.Type[MinusPowerOf2], _coconut.typing.Type[MinusPowerOf2MinusOne], _coconut.typing.Type[OtherInteger]], ...]]'  #89 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IntegerSymbolic]]'  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_union_variants = ('Zero', 'PowerOf2', 'PowerOf2MinusOne', 'MinusPowerOf2', 'MinusPowerOf2MinusOne', 'OtherInteger')  #89 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IntegerSymbolic = _coconut.class_named(_coconut_py_str('IntegerSymbolic'))(_coconut_union_IntegerSymbolic)  #89 (line in Coconut source)
class Zero(_coconut_union_IntegerSymbolic, _coconut.collections.namedtuple("Zero", ()), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ()  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

class PowerOf2(_coconut_union_IntegerSymbolic, _coconut.NamedTuple("PowerOf2", [("w", 'int')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('w',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        w: int  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w',))  #96 (line in Coconut source)
class PowerOf2MinusOne(_coconut_union_IntegerSymbolic, _coconut.NamedTuple("PowerOf2MinusOne", [("w", 'int')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('w',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        w: int  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w',))  #97 (line in Coconut source)
class MinusPowerOf2(_coconut_union_IntegerSymbolic, _coconut.NamedTuple("MinusPowerOf2", [("w", 'int')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('w',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        w: int  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w',))  #98 (line in Coconut source)
class MinusPowerOf2MinusOne(_coconut_union_IntegerSymbolic, _coconut.NamedTuple("MinusPowerOf2MinusOne", [("w", 'int')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('w',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        w: int  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w',))  #99 (line in Coconut source)
class OtherInteger(_coconut_union_IntegerSymbolic, _coconut.NamedTuple("OtherInteger", [("n", 'int')]), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('n',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        n: int  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #100 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    IntegerSymbolic: _coconut.typing.TypeAlias = Zero | PowerOf2 | PowerOf2MinusOne | MinusPowerOf2 | MinusPowerOf2MinusOne | OtherInteger  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _coconut_union_IntegerSymbolic.__union_variants__ = (Zero, PowerOf2, PowerOf2MinusOne, MinusPowerOf2, MinusPowerOf2MinusOne, OtherInteger)  #89 (line in Coconut source)
    _coconut_union_IntegerSymbolic.__union__ = _coconut_union_IntegerSymbolic  #89 (line in Coconut source)
    IntegerSymbolic = _coconut_union_IntegerSymbolic  #89 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def guessIntegerSymbolic(n: int) -> IntegerSymbolic:  #103 (line in Coconut source)
    """
    guessIntegerSymbolic :: Integer -> IntegerSymbolic
    """  #106 (line in Coconut source)
    if n == 0:  #107 (line in Coconut source)
        return Zero()  #107 (line in Coconut source)
    return _coconut_tail_call_of(_symbolic)(n, max(  #107 (line in Coconut source)
        # (of the two powers next to it, the one that it or its successor is)
        (abs(n) + 1).bit_length() - 1, 0))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guessIntegerSymbolic)  #103 (line in Coconut source)


def _symbolic(n: int, w: int) -> IntegerSymbolic:  #113 (line in Coconut source)
    return (PowerOf2(w) if n == 2**w  #114 (line in Coconut source)
        else MinusPowerOf2(w) if n == -(2**w)  #115 (line in Coconut source)
        else PowerOf2MinusOne(w) if n == 2**w - 1  #116 (line in Coconut source)
        else MinusPowerOf2MinusOne(w) if n == -(2**w - 1)  #117 (line in Coconut source)
        else OtherInteger(n))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbolic)  #113 (line in Coconut source)


class _coconut_union_IntegerBoundsSymbolic(_coconut.union_base):  #122 (line in Coconut source)
    """
    data IntegerBoundsSymbolic = BitUInt Word8 | BitSInt Word8 | OtherIntegerBounds (Maybe IntegerSymbolic) (Maybe IntegerSymbolic)
    """  #125 (line in Coconut source)

    __slots__ = ()  #122 (line in Coconut source)
    if TYPE_CHECKING:  #122 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BitUInt], _coconut.typing.Type[BitSInt], _coconut.typing.Type[OtherIntegerBounds]], ...]]'  #122 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IntegerBoundsSymbolic]]'  #122 (line in Coconut source)
    else:  #122 (line in Coconut source)
        _coconut_union_variants = ('BitUInt', 'BitSInt', 'OtherIntegerBounds')  #122 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IntegerBoundsSymbolic = _coconut.class_named(_coconut_py_str('IntegerBoundsSymbolic'))(_coconut_union_IntegerBoundsSymbolic)  #122 (line in Coconut source)
class BitUInt(_coconut_union_IntegerBoundsSymbolic, _coconut.NamedTuple("BitUInt", [("w", 'int')]), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('w',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        w: int  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w',))  #127 (line in Coconut source)
class BitSInt(_coconut_union_IntegerBoundsSymbolic, _coconut.NamedTuple("BitSInt", [("w", 'int')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('w',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        w: int  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w',))  #128 (line in Coconut source)
class OtherIntegerBounds(_coconut_union_IntegerBoundsSymbolic, _coconut.NamedTuple("OtherIntegerBounds", [("lower", '_coconut.typing.Optional[IntegerSymbolic]'), ("upper", '_coconut.typing.Optional[IntegerSymbolic]')]), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        lower: _coconut.typing.Optional[IntegerSymbolic]  #129 (line in Coconut source)
        upper: _coconut.typing.Optional[IntegerSymbolic]  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #129 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    IntegerBoundsSymbolic: _coconut.typing.TypeAlias = BitUInt | BitSInt | OtherIntegerBounds  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    _coconut_union_IntegerBoundsSymbolic.__union_variants__ = (BitUInt, BitSInt, OtherIntegerBounds)  #122 (line in Coconut source)
    _coconut_union_IntegerBoundsSymbolic.__union__ = _coconut_union_IntegerBoundsSymbolic  #122 (line in Coconut source)
    IntegerBoundsSymbolic = _coconut_union_IntegerBoundsSymbolic  #122 (line in Coconut source)

if TYPE_CHECKING:  #132 (line in Coconut source)
    def guessIntegerBoundsSymbolic(bounds: Bounds[int]) -> IntegerBoundsSymbolic:  #132 (line in Coconut source)
        """
    guessIntegerBoundsSymbolic :: Bounds Integer -> IntegerBoundsSymbolic
    -- such as BitUInt(8) for 0 to 255
    """  #132 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #132 (line in Coconut source)
            if _coconut.isinstance(bounds, Bounds):  #132 (line in Coconut source)
                pass  #132 (line in Coconut source)
            else:  #132 (line in Coconut source)
                _coconut.match_must_be_total(bounds)  #132 (line in Coconut source)
        if _coconut.isinstance(bounds, Bounds):  #138 (line in Coconut source)
            lo = bounds.lower  #138 (line in Coconut source)
            hi = bounds.upper  #138 (line in Coconut source)
            _coconut_case_match_to_0 = (_maybe_symbolic)(lo), (_maybe_symbolic)(hi)  #139 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
            if not TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #140 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #140 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #140 (line in Coconut source)
                    w = _coconut.unmatched  #140 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #140 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_case_match_to_0[0]  #140 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_case_match_to_0[1]  #140 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_14, Zero)) and (_coconut.isinstance(_coconut_match_temp_15, PowerOf2MinusOne)):  #140 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, Zero, 'Zero', 0)  #140 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_15, PowerOf2MinusOne, 'PowerOf2MinusOne', 1)  #140 (line in Coconut source)
                        if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #140 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_17[0]  #140 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #140 (line in Coconut source)
                if _coconut_case_match_check_0:  #140 (line in Coconut source)
                    w = _coconut_match_set_name_w  #140 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #140 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Zero(), PowerOf2MinusOne(w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
                return BitUInt(w)  #140 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #141 (line in Coconut source)
                    if not TYPE_CHECKING:  #141 (line in Coconut source)
                        try:  #141 (line in Coconut source)
                            _coconut_match_temp_18 = w  #141 (line in Coconut source)
                        except _coconut.NameError:  #141 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_sentinel  #141 (line in Coconut source)
                    if TYPE_CHECKING:  #141 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
                        assert not _coconut.isinstance(_coconut_case_match_to_0[0], Zero)  #141 (line in Coconut source)
                        _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #141 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #141 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut.unmatched  #141 (line in Coconut source)
                        w = _coconut.unmatched  #141 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #141 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_case_match_to_0[0]  #141 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_case_match_to_0[1]  #141 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_19, MinusPowerOf2)) and (_coconut.isinstance(_coconut_match_temp_20, PowerOf2MinusOne)):  #141 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, MinusPowerOf2, 'MinusPowerOf2', 1)  #141 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, PowerOf2MinusOne, 'PowerOf2MinusOne', 1)  #141 (line in Coconut source)
                            if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #141 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_21[0]  #141 (line in Coconut source)
                                w = _coconut_match_set_name_w  #141 (line in Coconut source)
                                if _coconut_match_temp_22[0] == w:  #141 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                        w = _coconut_match_temp_18  #141 (line in Coconut source)
                        if _coconut_match_temp_18 is _coconut_sentinel:  #141 (line in Coconut source)
                            del w  #141 (line in Coconut source)
                    if _coconut_case_match_check_0:  #141 (line in Coconut source)
                        w = _coconut_match_set_name_w  #141 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #141 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (MinusPowerOf2(w), PowerOf2MinusOne(==w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
                    return BitSInt(w + 1)  #141 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #142 (line in Coconut source)
                    if TYPE_CHECKING:  #142 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #142 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut.unmatched  #142 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut.unmatched  #142 (line in Coconut source)
                        l = _coconut.unmatched  #142 (line in Coconut source)
                        u = _coconut.unmatched  #142 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #142 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_case_match_to_0[0]  #142 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_case_match_to_0[1]  #142 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                    if _coconut_case_match_check_0:  #142 (line in Coconut source)
                        l = _coconut_match_set_name_l  #142 (line in Coconut source)
                        u = _coconut_match_set_name_u  #142 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #142 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (l, u)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
                    return OtherIntegerBounds(l, u)  #142 (line in Coconut source)


            raise _coconut_MatchError('match lo |> _maybe_symbolic, hi |> _maybe_symbolic:', _coconut_case_match_to_0)  #139 (line in Coconut source)

        raise _coconut.NotImplementedError  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    @_coconut_match_params('1 bounds', {"bounds": 'Bounds[int]', "return": 'IntegerBoundsSymbolic'})  #132 (line in Coconut source)
    def guessIntegerBoundsSymbolic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
        """
    guessIntegerBoundsSymbolic :: Bounds Integer -> IntegerBoundsSymbolic
    -- such as BitUInt(8) for 0 to 255
    """  #132 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        if not _coconut_match_check_2:  #138 (line in Coconut source)
            if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Bounds if TYPE_CHECKING or _coconut_type(Bounds) is _coconut_type else _coconut_checkable(Bounds)):  #138 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, Bounds, 'Bounds', 2)  #138 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_24[0]  #138 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_24[1]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_2 = True  #138 (line in Coconut source)
            if _coconut_match_check_2:  #138 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #138 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #138 (line in Coconut source)

                _coconut_case_match_to_0 = (_maybe_symbolic)(lo), (_maybe_symbolic)(hi)  #139 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
                if not TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #140 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #140 (line in Coconut source)
                    if TYPE_CHECKING:  #140 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #140 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut.unmatched  #140 (line in Coconut source)
                        w = _coconut.unmatched  #140 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #140 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_case_match_to_0[0]  #140 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_case_match_to_0[1]  #140 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_14, Zero)) and (_coconut.isinstance(_coconut_match_temp_15, PowerOf2MinusOne)):  #140 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Zero and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, Zero, 'Zero', 0)  #140 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is PowerOf2MinusOne and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, PowerOf2MinusOne, 'PowerOf2MinusOne', 1)  #140 (line in Coconut source)
                            if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #140 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_17[0]  #140 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #140 (line in Coconut source)
                    if _coconut_case_match_check_0:  #140 (line in Coconut source)
                        w = _coconut_match_set_name_w  #140 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #140 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Zero(), PowerOf2MinusOne(w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
                    return BitUInt(w)  #140 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #141 (line in Coconut source)
                        if not TYPE_CHECKING:  #141 (line in Coconut source)
                            try:  #141 (line in Coconut source)
                                _coconut_match_temp_18 = w  #141 (line in Coconut source)
                            except _coconut.NameError:  #141 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_sentinel  #141 (line in Coconut source)
                        if TYPE_CHECKING:  #141 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
                            assert not _coconut.isinstance(_coconut_case_match_to_0[0], Zero)  #141 (line in Coconut source)
                            _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #141 (line in Coconut source)
                            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #141 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut.unmatched  #141 (line in Coconut source)
                            w = _coconut.unmatched  #141 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #141 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_case_match_to_0[0]  #141 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_case_match_to_0[1]  #141 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_19, MinusPowerOf2)) and (_coconut.isinstance(_coconut_match_temp_20, PowerOf2MinusOne)):  #141 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is MinusPowerOf2 and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, MinusPowerOf2, 'MinusPowerOf2', 1)  #141 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is PowerOf2MinusOne and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, PowerOf2MinusOne, 'PowerOf2MinusOne', 1)  #141 (line in Coconut source)
                                if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #141 (line in Coconut source)
                                    _coconut_match_set_name_w = _coconut_match_temp_21[0]  #141 (line in Coconut source)
                                    w = _coconut_match_set_name_w  #141 (line in Coconut source)
                                    if _coconut_match_temp_22[0] == w:  #141 (line in Coconut source)
                                        _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                            w = _coconut_match_temp_18  #141 (line in Coconut source)
                            if _coconut_match_temp_18 is _coconut_sentinel:  #141 (line in Coconut source)
                                del w  #141 (line in Coconut source)
                        if _coconut_case_match_check_0:  #141 (line in Coconut source)
                            w = _coconut_match_set_name_w  #141 (line in Coconut source)
                        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #141 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (MinusPowerOf2(w), PowerOf2MinusOne(==w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
                        return BitSInt(w + 1)  #141 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #142 (line in Coconut source)
                        if TYPE_CHECKING:  #142 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
                            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #142 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut.unmatched  #142 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut.unmatched  #142 (line in Coconut source)
                            l = _coconut.unmatched  #142 (line in Coconut source)
                            u = _coconut.unmatched  #142 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #142 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_case_match_to_0[0]  #142 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_case_match_to_0[1]  #142 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                        if _coconut_case_match_check_0:  #142 (line in Coconut source)
                            l = _coconut_match_set_name_l  #142 (line in Coconut source)
                            u = _coconut_match_set_name_u  #142 (line in Coconut source)
                        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #142 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (l, u)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
                        return OtherIntegerBounds(l, u)  #142 (line in Coconut source)


                raise _coconut_MatchError('match lo |> _maybe_symbolic, hi |> _maybe_symbolic:', _coconut_case_match_to_0)  #139 (line in Coconut source)


        if _coconut_match_check_2 is False:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def guessIntegerBoundsSymbolic', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)




@_coconut_tco  #145 (line in Coconut source)
def _maybe_symbolic(n: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[IntegerSymbolic]:  #145 (line in Coconut source)
    if n is None:  #146 (line in Coconut source)
        return None  #146 (line in Coconut source)
    return _coconut_tail_call_of(guessIntegerSymbolic)(n)  #146 (line in Coconut source)


# Codecs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_symbolic)  #145 (line in Coconut source)


@deriving(Ord, Read)  #152 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Union'))  #153 (line in Coconut source)
class _coconut_union_Union(_coconut.union_base):  #153 (line in Coconut source)
    """
    data Union = PossiblyJointUnion | DisjointUnion
    -- whether what's read can be right for both of two codecs, where the first
    --  is then taken, or only for one
    """  #158 (line in Coconut source)

    __slots__ = ()  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PossiblyJointUnion], _coconut.typing.Type[DisjointUnion]], ...]]'  #153 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Union]]'  #153 (line in Coconut source)
    else:  #153 (line in Coconut source)
        _coconut_union_variants = ('PossiblyJointUnion', 'DisjointUnion')  #153 (line in Coconut source)
class PossiblyJointUnion(_coconut_union_Union, _coconut.collections.namedtuple("PossiblyJointUnion", ()), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ()  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)

class DisjointUnion(_coconut_union_Union, _coconut.collections.namedtuple("DisjointUnion", ()), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ()  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)



if TYPE_CHECKING:  #153 (line in Coconut source)
    Union: _coconut.typing.TypeAlias = PossiblyJointUnion | DisjointUnion  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    _coconut_union_Union.__union_variants__ = (PossiblyJointUnion, DisjointUnion)  #153 (line in Coconut source)
    _coconut_union_Union.__union__ = _coconut_union_Union  #153 (line in Coconut source)
    Union = _coconut_union_Union  #153 (line in Coconut source)

_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #234 (line in Coconut source)
_coconut_typevar_J_0 = _coconut.typing.TypeVar("_coconut_typevar_J_0", infer_variance=True)  #238 (line in Coconut source)
if TYPE_CHECKING:  #164 (line in Coconut source)
    class _coconut_type_first_Codec(_coconut.type_first['Codec']): pass  # pyright: ignore[reportMissingTypeArgument]  #164 (line in Coconut source)
class _coconut_union_Codec(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #164 (line in Coconut source)
    """
    data Codec context input output
    -- how to write an input and read an output, which most codecs have the same
    --  type for (JSONCodec[A]). A codec is for values, or for (some of) an
    --  object's fields (JSONObjectCodec[A]), which is what Haskell's context
    --  says.
    """  #171 (line in Coconut source)

    # (for values)
    __slots__ = ()  #164 (line in Coconut source)
    if TYPE_CHECKING:  #164 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Codec[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #164 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Codec[_coconut.typing.Any, _coconut.typing.Any]]]'  #164 (line in Coconut source)
    else:  #164 (line in Coconut source)
        _coconut_union_variants = ('NullCodec', 'BoolCodec', 'StringCodec', 'IntegerCodec', 'NumberCodec', 'MapCodec', 'ValueCodec', 'ArrayOfCodec', 'ObjectOfCodec', 'EqCodec', 'CommentCodec', 'ReferenceCodec', 'BimapCodec', 'EitherCodec', 'DiscriminatedUnionCodec', 'RequiredKeyCodec', 'OptionalKeyCodec', 'OptionalKeyWithDefaultCodec', 'OptionalKeyWithOmittedDefaultCodec', 'PureCodec', 'ApCodec', 'CodecOf')  #164 (line in Coconut source)

    @_coconut_tco  #231 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[NullCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BoolCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], StringCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], IntegerCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], NumberCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], MapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ValueCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ArrayOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ObjectOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EqCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CommentCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ReferenceCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BimapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EitherCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], DiscriminatedUnionCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], RequiredKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithOmittedDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], PureCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ApCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CodecOf[_coconut_typevar_I_0, _coconut_typevar_O_0]], func: _coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_B_1]) -> Codec[_coconut_typevar_I_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #231 (line in Coconut source)
        return _coconut_tail_call_of(rmapCodec)(func, self)  #231 (line in Coconut source)


    @staticmethod  #233 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_2) -> Codec[T.Any, _coconut_typevar_B_2]:  #234 (line in Coconut source)
        return PureCodec(x)  #234 (line in Coconut source)


    @_coconut_tco  #236 (line in Coconut source)
    def __ap__(self: _coconut.typing.Union[NullCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BoolCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], StringCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], IntegerCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], NumberCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], MapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ValueCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ArrayOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ObjectOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EqCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CommentCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ReferenceCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BimapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EitherCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], DiscriminatedUnionCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], RequiredKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithOmittedDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], PureCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ApCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CodecOf[_coconut_typevar_I_0, _coconut_typevar_O_0]], other: T.Any) -> Codec[_coconut_typevar_I_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #236 (line in Coconut source)
        return _coconut_tail_call_of(apCodec)(self, other)  #236 (line in Coconut source)


    @_coconut_tco  #238 (line in Coconut source)
    def getting(self: _coconut.typing.Union[NullCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BoolCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], StringCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], IntegerCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], NumberCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], MapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ValueCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ArrayOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ObjectOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EqCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CommentCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ReferenceCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BimapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EitherCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], DiscriminatedUnionCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], RequiredKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithOmittedDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], PureCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ApCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CodecOf[_coconut_typevar_I_0, _coconut_typevar_O_0]], func: _coconut.typing.Callable[[_coconut_typevar_J_0], _coconut_typevar_I_0]) -> Codec[_coconut_typevar_J_0, _coconut_typevar_O_0]:  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
        """(.=), as a method."""  #239 (line in Coconut source)
        return _coconut_tail_call_of(lmapCodec)(func, self)  #240 (line in Coconut source)


    @_coconut_tco  #242 (line in Coconut source)
    def __show__(self: _coconut.typing.Union[NullCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BoolCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], StringCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], IntegerCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], NumberCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], MapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ValueCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ArrayOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ObjectOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EqCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CommentCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ReferenceCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BimapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EitherCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], DiscriminatedUnionCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], RequiredKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithOmittedDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], PureCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ApCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CodecOf[_coconut_typevar_I_0, _coconut_typevar_O_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #242 (line in Coconut source)
        return _coconut_tail_call_of(showCodecABit)(self)  #242 (line in Coconut source)


    @_coconut_tco  #244 (line in Coconut source)
    def __repr__(self: _coconut.typing.Union[NullCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BoolCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], StringCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], IntegerCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], NumberCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], MapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ValueCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ArrayOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ObjectOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EqCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CommentCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ReferenceCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BimapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EitherCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], DiscriminatedUnionCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], RequiredKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithOmittedDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], PureCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ApCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CodecOf[_coconut_typevar_I_0, _coconut_typevar_O_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #244 (line in Coconut source)
        return _coconut_tail_call_of(showCodecABit)(self)  #244 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #164 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Codec = _coconut.class_named(_coconut_py_str('Codec'))(_coconut_union_Codec)  #164 (line in Coconut source)
class NullCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.collections.namedtuple("NullCodec", ()), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ()  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)

if TYPE_CHECKING:  #175 (line in Coconut source)
    class _coconut_data_tuple_BoolCodec(_coconut.typing.Tuple['_coconut.typing.Optional[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #175 (line in Coconut source)
        pass  #175 (line in Coconut source)
    class _coconut_data_fields_BoolCodec(_coconut_type_first_Codec, _coconut_data_tuple_BoolCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #175 (line in Coconut source)
        __match_args__ = ('name',)  #175 (line in Coconut source)
        def __new__(cls, name: '_coconut.typing.Optional[str]') -> 'BoolCodec[_coconut.typing.Any, _coconut.typing.Any]':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
        @_coconut.property  #175 (line in Coconut source)
        def name(self) -> '_coconut.typing.Optional[str]':  #175 (line in Coconut source)
            raise _coconut.NotImplementedError()  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    class _coconut_data_fields_BoolCodec(_coconut.NamedTuple("BoolCodec", [("name", '_coconut.typing.Optional[str]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #175 (line in Coconut source)
        __slots__ = ()  #175 (line in Coconut source)
class BoolCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_BoolCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('name',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #175 (line in Coconut source)
if TYPE_CHECKING:  #176 (line in Coconut source)
    class _coconut_data_tuple_StringCodec(_coconut.typing.Tuple['_coconut.typing.Optional[str]', 'StringBounds'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #176 (line in Coconut source)
        pass  #176 (line in Coconut source)
    class _coconut_data_fields_StringCodec(_coconut_type_first_Codec, _coconut_data_tuple_StringCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #176 (line in Coconut source)
        __match_args__ = ('name', 'bounds')  #176 (line in Coconut source)
        def __new__(cls, name: '_coconut.typing.Optional[str]', bounds: 'StringBounds') -> 'StringCodec[_coconut.typing.Any, _coconut.typing.Any]':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def name(self) -> '_coconut.typing.Optional[str]':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def bounds(self) -> 'StringBounds':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    class _coconut_data_fields_StringCodec(_coconut.NamedTuple("StringCodec", [("name", '_coconut.typing.Optional[str]'), ("bounds", 'StringBounds')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #176 (line in Coconut source)
        __slots__ = ()  #176 (line in Coconut source)
class StringCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_StringCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('name', 'bounds')  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #176 (line in Coconut source)
        bounds: StringBounds  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, bounds,) = _coconut.data_field_getters(2)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'bounds'))  #176 (line in Coconut source)
if TYPE_CHECKING:  #177 (line in Coconut source)
    class _coconut_data_tuple_IntegerCodec(_coconut.typing.Tuple['_coconut.typing.Optional[str]', 'Bounds[int]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #177 (line in Coconut source)
        pass  #177 (line in Coconut source)
    class _coconut_data_fields_IntegerCodec(_coconut_type_first_Codec, _coconut_data_tuple_IntegerCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #177 (line in Coconut source)
        __match_args__ = ('name', 'bounds')  #177 (line in Coconut source)
        def __new__(cls, name: '_coconut.typing.Optional[str]', bounds: 'Bounds[int]') -> 'IntegerCodec[_coconut.typing.Any, _coconut.typing.Any]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def name(self) -> '_coconut.typing.Optional[str]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def bounds(self) -> 'Bounds[int]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    class _coconut_data_fields_IntegerCodec(_coconut.NamedTuple("IntegerCodec", [("name", '_coconut.typing.Optional[str]'), ("bounds", 'Bounds[int]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #177 (line in Coconut source)
        __slots__ = ()  #177 (line in Coconut source)
class IntegerCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_IntegerCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #177 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('name', 'bounds')  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #177 (line in Coconut source)
        bounds: Bounds[int]  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, bounds,) = _coconut.data_field_getters(2)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'bounds'))  #177 (line in Coconut source)
if TYPE_CHECKING:  #178 (line in Coconut source)
    class _coconut_data_tuple_NumberCodec(_coconut.typing.Tuple['_coconut.typing.Optional[str]', 'Bounds[Scientific]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #178 (line in Coconut source)
        pass  #178 (line in Coconut source)
    class _coconut_data_fields_NumberCodec(_coconut_type_first_Codec, _coconut_data_tuple_NumberCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #178 (line in Coconut source)
        __match_args__ = ('name', 'bounds')  #178 (line in Coconut source)
        def __new__(cls, name: '_coconut.typing.Optional[str]', bounds: 'Bounds[Scientific]') -> 'NumberCodec[_coconut.typing.Any, _coconut.typing.Any]':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
        @_coconut.property  #178 (line in Coconut source)
        def name(self) -> '_coconut.typing.Optional[str]':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
        @_coconut.property  #178 (line in Coconut source)
        def bounds(self) -> 'Bounds[Scientific]':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    class _coconut_data_fields_NumberCodec(_coconut.NamedTuple("NumberCodec", [("name", '_coconut.typing.Optional[str]'), ("bounds", 'Bounds[Scientific]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #178 (line in Coconut source)
        __slots__ = ()  #178 (line in Coconut source)
class NumberCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_NumberCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #178 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('name', 'bounds')  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #178 (line in Coconut source)
        bounds: Bounds[Scientific]  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, bounds,) = _coconut.data_field_getters(2)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'bounds'))  #178 (line in Coconut source)
if TYPE_CHECKING:  #179 (line in Coconut source)
    class _coconut_data_tuple_MapCodec(_coconut.typing.Tuple['T.Any', 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #179 (line in Coconut source)
        pass  #179 (line in Coconut source)
    class _coconut_data_fields_MapCodec(_coconut_type_first_Codec, _coconut_data_tuple_MapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #179 (line in Coconut source)
        __match_args__ = ('key', 'codec')  #179 (line in Coconut source)
        def __new__(cls, key: 'T.Any', codec: 'Codec[T.Any, T.Any]') -> 'MapCodec[_coconut.typing.Any, _coconut.typing.Any]':  #179 (line in Coconut source)
            raise _coconut.NotImplementedError()  #179 (line in Coconut source)
        @_coconut.property  #179 (line in Coconut source)
        def key(self) -> 'T.Any':  #179 (line in Coconut source)
            raise _coconut.NotImplementedError()  #179 (line in Coconut source)
        @_coconut.property  #179 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #179 (line in Coconut source)
            raise _coconut.NotImplementedError()  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    class _coconut_data_fields_MapCodec(_coconut.NamedTuple("MapCodec", [("key", 'T.Any'), ("codec", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #179 (line in Coconut source)
        __slots__ = ()  #179 (line in Coconut source)
class MapCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_MapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('key', 'codec')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        key: T.Any  #179 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, codec,) = _coconut.data_field_getters(2)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'codec'))  #179 (line in Coconut source)
class ValueCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.collections.namedtuple("ValueCodec", ()), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ()  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)

if TYPE_CHECKING:  #181 (line in Coconut source)
    class _coconut_data_tuple_ArrayOfCodec(_coconut.typing.Tuple['_coconut.typing.Optional[str]', 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #181 (line in Coconut source)
        pass  #181 (line in Coconut source)
    class _coconut_data_fields_ArrayOfCodec(_coconut_type_first_Codec, _coconut_data_tuple_ArrayOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #181 (line in Coconut source)
        __match_args__ = ('name', 'codec')  #181 (line in Coconut source)
        def __new__(cls, name: '_coconut.typing.Optional[str]', codec: 'Codec[T.Any, T.Any]') -> 'ArrayOfCodec[_coconut.typing.Any, _coconut.typing.Any]':  #181 (line in Coconut source)
            raise _coconut.NotImplementedError()  #181 (line in Coconut source)
        @_coconut.property  #181 (line in Coconut source)
        def name(self) -> '_coconut.typing.Optional[str]':  #181 (line in Coconut source)
            raise _coconut.NotImplementedError()  #181 (line in Coconut source)
        @_coconut.property  #181 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #181 (line in Coconut source)
            raise _coconut.NotImplementedError()  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    class _coconut_data_fields_ArrayOfCodec(_coconut.NamedTuple("ArrayOfCodec", [("name", '_coconut.typing.Optional[str]'), ("codec", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #181 (line in Coconut source)
        __slots__ = ()  #181 (line in Coconut source)
class ArrayOfCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_ArrayOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('name', 'codec')  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #181 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, codec,) = _coconut.data_field_getters(2)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'codec'))  #181 (line in Coconut source)
if TYPE_CHECKING:  #182 (line in Coconut source)
    class _coconut_data_tuple_ObjectOfCodec(_coconut.typing.Tuple['_coconut.typing.Optional[str]', 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #182 (line in Coconut source)
        pass  #182 (line in Coconut source)
    class _coconut_data_fields_ObjectOfCodec(_coconut_type_first_Codec, _coconut_data_tuple_ObjectOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #182 (line in Coconut source)
        __match_args__ = ('name', 'codec')  #182 (line in Coconut source)
        def __new__(cls, name: '_coconut.typing.Optional[str]', codec: 'Codec[T.Any, T.Any]') -> 'ObjectOfCodec[_coconut.typing.Any, _coconut.typing.Any]':  #182 (line in Coconut source)
            raise _coconut.NotImplementedError()  #182 (line in Coconut source)
        @_coconut.property  #182 (line in Coconut source)
        def name(self) -> '_coconut.typing.Optional[str]':  #182 (line in Coconut source)
            raise _coconut.NotImplementedError()  #182 (line in Coconut source)
        @_coconut.property  #182 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #182 (line in Coconut source)
            raise _coconut.NotImplementedError()  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    class _coconut_data_fields_ObjectOfCodec(_coconut.NamedTuple("ObjectOfCodec", [("name", '_coconut.typing.Optional[str]'), ("codec", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #182 (line in Coconut source)
        __slots__ = ()  #182 (line in Coconut source)
class ObjectOfCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_ObjectOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('name', 'codec')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #182 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, codec,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'codec'))  #182 (line in Coconut source)
if TYPE_CHECKING:  #183 (line in Coconut source)
    class _coconut_data_tuple_EqCodec(_coconut.typing.Tuple['T.Any', 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #183 (line in Coconut source)
        pass  #183 (line in Coconut source)
    class _coconut_data_fields_EqCodec(_coconut_type_first_Codec, _coconut_data_tuple_EqCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #183 (line in Coconut source)
        __match_args__ = ('value', 'codec')  #183 (line in Coconut source)
        def __new__(cls, value: 'T.Any', codec: 'Codec[T.Any, T.Any]') -> 'EqCodec[_coconut.typing.Any, _coconut.typing.Any]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def value(self) -> 'T.Any':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    class _coconut_data_fields_EqCodec(_coconut.NamedTuple("EqCodec", [("value", 'T.Any'), ("codec", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #183 (line in Coconut source)
        __slots__ = ()  #183 (line in Coconut source)
class EqCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_EqCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('value', 'codec')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        value: T.Any  #183 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, codec,) = _coconut.data_field_getters(2)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'codec'))  #183 (line in Coconut source)
if TYPE_CHECKING:  #184 (line in Coconut source)
    class _coconut_data_tuple_CommentCodec(_coconut.typing.Tuple['str', 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #184 (line in Coconut source)
        pass  #184 (line in Coconut source)
    class _coconut_data_fields_CommentCodec(_coconut_type_first_Codec, _coconut_data_tuple_CommentCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #184 (line in Coconut source)
        __match_args__ = ('comment', 'codec')  #184 (line in Coconut source)
        def __new__(cls, comment: 'str', codec: 'Codec[T.Any, T.Any]') -> 'CommentCodec[_coconut.typing.Any, _coconut.typing.Any]':  #184 (line in Coconut source)
            raise _coconut.NotImplementedError()  #184 (line in Coconut source)
        @_coconut.property  #184 (line in Coconut source)
        def comment(self) -> 'str':  #184 (line in Coconut source)
            raise _coconut.NotImplementedError()  #184 (line in Coconut source)
        @_coconut.property  #184 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #184 (line in Coconut source)
            raise _coconut.NotImplementedError()  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    class _coconut_data_fields_CommentCodec(_coconut.NamedTuple("CommentCodec", [("comment", 'str'), ("codec", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #184 (line in Coconut source)
        __slots__ = ()  #184 (line in Coconut source)
class CommentCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_CommentCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('comment', 'codec')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        comment: str  #184 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment, codec,) = _coconut.data_field_getters(2)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment', 'codec'))  #184 (line in Coconut source)
if TYPE_CHECKING:  #185 (line in Coconut source)
    class _coconut_data_tuple_ReferenceCodec(_coconut.typing.Tuple['str', 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #185 (line in Coconut source)
        pass  #185 (line in Coconut source)
    class _coconut_data_fields_ReferenceCodec(_coconut_type_first_Codec, _coconut_data_tuple_ReferenceCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #185 (line in Coconut source)
        __match_args__ = ('name', 'codec')  #185 (line in Coconut source)
        def __new__(cls, name: 'str', codec: 'Codec[T.Any, T.Any]') -> 'ReferenceCodec[_coconut.typing.Any, _coconut.typing.Any]':  #185 (line in Coconut source)
            raise _coconut.NotImplementedError()  #185 (line in Coconut source)
        @_coconut.property  #185 (line in Coconut source)
        def name(self) -> 'str':  #185 (line in Coconut source)
            raise _coconut.NotImplementedError()  #185 (line in Coconut source)
        @_coconut.property  #185 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #185 (line in Coconut source)
            raise _coconut.NotImplementedError()  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    class _coconut_data_fields_ReferenceCodec(_coconut.NamedTuple("ReferenceCodec", [("name", 'str'), ("codec", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #185 (line in Coconut source)
        __slots__ = ()  #185 (line in Coconut source)
class ReferenceCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_ReferenceCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('name', 'codec')  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        name: str  #185 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, codec,) = _coconut.data_field_getters(2)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'codec'))  #185 (line in Coconut source)

# (for either)
if TYPE_CHECKING:  #188 (line in Coconut source)
    class _coconut_data_tuple_BimapCodec(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], Either[str, T.Any]]', '_coconut.typing.Callable[[T.Any], T.Any]', 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #188 (line in Coconut source)
        pass  #188 (line in Coconut source)
    class _coconut_data_fields_BimapCodec(_coconut_type_first_Codec, _coconut_data_tuple_BimapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #188 (line in Coconut source)
        __match_args__ = ('reading', 'writing', 'codec')  #188 (line in Coconut source)
        def __new__(cls,  #188 (line in Coconut source)
            reading: '_coconut.typing.Callable[[T.Any], Either[str, T.Any]]',  #189 (line in Coconut source)
            writing: '_coconut.typing.Callable[[T.Any], T.Any]',  #190 (line in Coconut source)
            codec: 'Codec[T.Any, T.Any]') -> 'BimapCodec[_coconut.typing.Any, _coconut.typing.Any]':  #191 (line in Coconut source)
            raise _coconut.NotImplementedError()  #188 (line in Coconut source)
        @_coconut.property  #188 (line in Coconut source)
        def reading(self) -> '_coconut.typing.Callable[[T.Any], Either[str, T.Any]]':  #188 (line in Coconut source)
            raise _coconut.NotImplementedError()  #188 (line in Coconut source)
        @_coconut.property  #188 (line in Coconut source)
        def writing(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #188 (line in Coconut source)
            raise _coconut.NotImplementedError()  #188 (line in Coconut source)
        @_coconut.property  #188 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #188 (line in Coconut source)
            raise _coconut.NotImplementedError()  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    class _coconut_data_fields_BimapCodec(_coconut.NamedTuple("BimapCodec", [("reading", '_coconut.typing.Callable[[T.Any], Either[str, T.Any]]'), ("writing", '_coconut.typing.Callable[[T.Any], T.Any]'), ("codec", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #188 (line in Coconut source)
        __slots__ = ()  #188 (line in Coconut source)
class BimapCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_BimapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('reading', 'writing', 'codec')  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        reading: _coconut.typing.Callable[[T.Any], Either[str, T.Any]]  #188 (line in Coconut source)
        writing: _coconut.typing.Callable[[T.Any], T.Any]  #188 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reading, writing, codec,) = _coconut.data_field_getters(3)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reading', 'writing', 'codec'))  #188 (line in Coconut source)

if TYPE_CHECKING:  #194 (line in Coconut source)
    class _coconut_data_tuple_EitherCodec(_coconut.typing.Tuple['Union', 'Codec[T.Any, T.Any]', 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #194 (line in Coconut source)
        pass  #194 (line in Coconut source)
    class _coconut_data_fields_EitherCodec(_coconut_type_first_Codec, _coconut_data_tuple_EitherCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #194 (line in Coconut source)
        __match_args__ = ('union', 'left', 'right')  #194 (line in Coconut source)
        def __new__(cls,  #194 (line in Coconut source)
            union: 'Union',  #195 (line in Coconut source)
            left: 'Codec[T.Any, T.Any]',  #196 (line in Coconut source)
            right: 'Codec[T.Any, T.Any]') -> 'EitherCodec[_coconut.typing.Any, _coconut.typing.Any]':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def union(self) -> 'Union':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def left(self) -> 'Codec[T.Any, T.Any]':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def right(self) -> 'Codec[T.Any, T.Any]':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    class _coconut_data_fields_EitherCodec(_coconut.NamedTuple("EitherCodec", [("union", 'Union'), ("left", 'Codec[T.Any, T.Any]'), ("right", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #194 (line in Coconut source)
        __slots__ = ()  #194 (line in Coconut source)
class EitherCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_EitherCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('union', 'left', 'right')  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        union: Union  #194 (line in Coconut source)
        left: Codec[T.Any, T.Any]  #194 (line in Coconut source)
        right: Codec[T.Any, T.Any]  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (union, left, right,) = _coconut.data_field_getters(3)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('union', 'left', 'right'))  #194 (line in Coconut source)

# (for objects)
if TYPE_CHECKING:  #201 (line in Coconut source)
    class _coconut_data_tuple_DiscriminatedUnionCodec(_coconut.typing.Tuple['str', '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]', 'T.Mapping[str, (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #201 (line in Coconut source)
        pass  #201 (line in Coconut source)
    class _coconut_data_fields_DiscriminatedUnionCodec(_coconut_type_first_Codec, _coconut_data_tuple_DiscriminatedUnionCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #201 (line in Coconut source)
        __match_args__ = ('propertyName', 'encoder', 'decoders')  #201 (line in Coconut source)
        def __new__(cls,  #201 (line in Coconut source)
            propertyName: 'str',  #202 (line in Coconut source)
            encoder: '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]',  #203 (line in Coconut source)
            decoders: 'T.Mapping[str, (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]') -> 'DiscriminatedUnionCodec[_coconut.typing.Any, _coconut.typing.Any]':  #204 (line in Coconut source)
            raise _coconut.NotImplementedError()  #201 (line in Coconut source)
        @_coconut.property  #201 (line in Coconut source)
        def propertyName(self) -> 'str':  #201 (line in Coconut source)
            raise _coconut.NotImplementedError()  #201 (line in Coconut source)
        @_coconut.property  #201 (line in Coconut source)
        def encoder(self) -> '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]':  #201 (line in Coconut source)
            raise _coconut.NotImplementedError()  #201 (line in Coconut source)
        @_coconut.property  #201 (line in Coconut source)
        def decoders(self) -> 'T.Mapping[str, (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]':  #201 (line in Coconut source)
            raise _coconut.NotImplementedError()  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    class _coconut_data_fields_DiscriminatedUnionCodec(_coconut.NamedTuple("DiscriminatedUnionCodec", [("propertyName", 'str'), ("encoder", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]'), ("decoders", 'T.Mapping[str, (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #201 (line in Coconut source)
        __slots__ = ()  #201 (line in Coconut source)
class DiscriminatedUnionCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_DiscriminatedUnionCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('propertyName', 'encoder', 'decoders')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        propertyName: str  #201 (line in Coconut source)
        encoder: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]  #201 (line in Coconut source)
        decoders: T.Mapping[str, (_coconut.typing.Tuple[str, Codec[T.Any, T.Any]])]  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propertyName, encoder, decoders,) = _coconut.data_field_getters(3)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propertyName', 'encoder', 'decoders'))  #201 (line in Coconut source)

if TYPE_CHECKING:  #207 (line in Coconut source)
    class _coconut_data_tuple_RequiredKeyCodec(_coconut.typing.Tuple['str', 'Codec[T.Any, T.Any]', '_coconut.typing.Optional[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #207 (line in Coconut source)
        pass  #207 (line in Coconut source)
    class _coconut_data_fields_RequiredKeyCodec(_coconut_type_first_Codec, _coconut_data_tuple_RequiredKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #207 (line in Coconut source)
        __match_args__ = ('key', 'codec', 'doc')  #207 (line in Coconut source)
        def __new__(cls, key: 'str', codec: 'Codec[T.Any, T.Any]', doc: '_coconut.typing.Optional[str]') -> 'RequiredKeyCodec[_coconut.typing.Any, _coconut.typing.Any]':  #207 (line in Coconut source)
            raise _coconut.NotImplementedError()  #207 (line in Coconut source)
        @_coconut.property  #207 (line in Coconut source)
        def key(self) -> 'str':  #207 (line in Coconut source)
            raise _coconut.NotImplementedError()  #207 (line in Coconut source)
        @_coconut.property  #207 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #207 (line in Coconut source)
            raise _coconut.NotImplementedError()  #207 (line in Coconut source)
        @_coconut.property  #207 (line in Coconut source)
        def doc(self) -> '_coconut.typing.Optional[str]':  #207 (line in Coconut source)
            raise _coconut.NotImplementedError()  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    class _coconut_data_fields_RequiredKeyCodec(_coconut.NamedTuple("RequiredKeyCodec", [("key", 'str'), ("codec", 'Codec[T.Any, T.Any]'), ("doc", '_coconut.typing.Optional[str]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #207 (line in Coconut source)
        __slots__ = ()  #207 (line in Coconut source)
class RequiredKeyCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_RequiredKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('key', 'codec', 'doc')  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        key: str  #207 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #207 (line in Coconut source)
        doc: _coconut.typing.Optional[str]  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, codec, doc,) = _coconut.data_field_getters(3)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'codec', 'doc'))  #207 (line in Coconut source)
if TYPE_CHECKING:  #208 (line in Coconut source)
    class _coconut_data_tuple_OptionalKeyCodec(_coconut.typing.Tuple['str', 'Codec[T.Any, T.Any]', '_coconut.typing.Optional[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #208 (line in Coconut source)
        pass  #208 (line in Coconut source)
    class _coconut_data_fields_OptionalKeyCodec(_coconut_type_first_Codec, _coconut_data_tuple_OptionalKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #208 (line in Coconut source)
        __match_args__ = ('key', 'codec', 'doc')  #208 (line in Coconut source)
        def __new__(cls, key: 'str', codec: 'Codec[T.Any, T.Any]', doc: '_coconut.typing.Optional[str]') -> 'OptionalKeyCodec[_coconut.typing.Any, _coconut.typing.Any]':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
        @_coconut.property  #208 (line in Coconut source)
        def key(self) -> 'str':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
        @_coconut.property  #208 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
        @_coconut.property  #208 (line in Coconut source)
        def doc(self) -> '_coconut.typing.Optional[str]':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    class _coconut_data_fields_OptionalKeyCodec(_coconut.NamedTuple("OptionalKeyCodec", [("key", 'str'), ("codec", 'Codec[T.Any, T.Any]'), ("doc", '_coconut.typing.Optional[str]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #208 (line in Coconut source)
        __slots__ = ()  #208 (line in Coconut source)
class OptionalKeyCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_OptionalKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('key', 'codec', 'doc')  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        key: str  #208 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #208 (line in Coconut source)
        doc: _coconut.typing.Optional[str]  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, codec, doc,) = _coconut.data_field_getters(3)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'codec', 'doc'))  #208 (line in Coconut source)

if TYPE_CHECKING:  #210 (line in Coconut source)
    class _coconut_data_tuple_OptionalKeyWithDefaultCodec(_coconut.typing.Tuple['str', 'Codec[T.Any, T.Any]', 'T.Any', '_coconut.typing.Optional[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #210 (line in Coconut source)
        pass  #210 (line in Coconut source)
    class _coconut_data_fields_OptionalKeyWithDefaultCodec(_coconut_type_first_Codec, _coconut_data_tuple_OptionalKeyWithDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #210 (line in Coconut source)
        __match_args__ = ('key', 'codec', 'default', 'doc')  #210 (line in Coconut source)
        def __new__(cls,  #210 (line in Coconut source)
            key: 'str',  #211 (line in Coconut source)
            codec: 'Codec[T.Any, T.Any]',  #212 (line in Coconut source)
            default: 'T.Any',  #213 (line in Coconut source)
            doc: '_coconut.typing.Optional[str]') -> 'OptionalKeyWithDefaultCodec[_coconut.typing.Any, _coconut.typing.Any]':  #214 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def key(self) -> 'str':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def default(self) -> 'T.Any':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def doc(self) -> '_coconut.typing.Optional[str]':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    class _coconut_data_fields_OptionalKeyWithDefaultCodec(_coconut.NamedTuple("OptionalKeyWithDefaultCodec", [("key", 'str'), ("codec", 'Codec[T.Any, T.Any]'), ("default", 'T.Any'), ("doc", '_coconut.typing.Optional[str]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #210 (line in Coconut source)
        __slots__ = ()  #210 (line in Coconut source)
class OptionalKeyWithDefaultCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_OptionalKeyWithDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('key', 'codec', 'default', 'doc')  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        key: str  #210 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #210 (line in Coconut source)
        default: T.Any  #210 (line in Coconut source)
        doc: _coconut.typing.Optional[str]  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, codec, default, doc,) = _coconut.data_field_getters(4)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'codec', 'default', 'doc'))  #210 (line in Coconut source)

if TYPE_CHECKING:  #217 (line in Coconut source)
    class _coconut_data_tuple_OptionalKeyWithOmittedDefaultCodec(_coconut.typing.Tuple['str', 'Codec[T.Any, T.Any]', 'T.Any', '_coconut.typing.Optional[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #217 (line in Coconut source)
        pass  #217 (line in Coconut source)
    class _coconut_data_fields_OptionalKeyWithOmittedDefaultCodec(_coconut_type_first_Codec, _coconut_data_tuple_OptionalKeyWithOmittedDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #217 (line in Coconut source)
        __match_args__ = ('key', 'codec', 'default', 'doc')  #217 (line in Coconut source)
        def __new__(cls,  #217 (line in Coconut source)
            key: 'str',  #218 (line in Coconut source)
            codec: 'Codec[T.Any, T.Any]',  #219 (line in Coconut source)
            default: 'T.Any',  #220 (line in Coconut source)
            doc: '_coconut.typing.Optional[str]') -> 'OptionalKeyWithOmittedDefaultCodec[_coconut.typing.Any, _coconut.typing.Any]':  #221 (line in Coconut source)
            raise _coconut.NotImplementedError()  #217 (line in Coconut source)
        @_coconut.property  #217 (line in Coconut source)
        def key(self) -> 'str':  #217 (line in Coconut source)
            raise _coconut.NotImplementedError()  #217 (line in Coconut source)
        @_coconut.property  #217 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #217 (line in Coconut source)
            raise _coconut.NotImplementedError()  #217 (line in Coconut source)
        @_coconut.property  #217 (line in Coconut source)
        def default(self) -> 'T.Any':  #217 (line in Coconut source)
            raise _coconut.NotImplementedError()  #217 (line in Coconut source)
        @_coconut.property  #217 (line in Coconut source)
        def doc(self) -> '_coconut.typing.Optional[str]':  #217 (line in Coconut source)
            raise _coconut.NotImplementedError()  #217 (line in Coconut source)
else:  #217 (line in Coconut source)
    class _coconut_data_fields_OptionalKeyWithOmittedDefaultCodec(_coconut.NamedTuple("OptionalKeyWithOmittedDefaultCodec", [("key", 'str'), ("codec", 'Codec[T.Any, T.Any]'), ("default", 'T.Any'), ("doc", '_coconut.typing.Optional[str]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #217 (line in Coconut source)
        __slots__ = ()  #217 (line in Coconut source)
class OptionalKeyWithOmittedDefaultCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_OptionalKeyWithOmittedDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('key', 'codec', 'default', 'doc')  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        key: str  #217 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #217 (line in Coconut source)
        default: T.Any  #217 (line in Coconut source)
        doc: _coconut.typing.Optional[str]  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, codec, default, doc,) = _coconut.data_field_getters(4)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'codec', 'default', 'doc'))  #217 (line in Coconut source)

if TYPE_CHECKING:  #224 (line in Coconut source)
    class _coconut_data_tuple_PureCodec(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #224 (line in Coconut source)
        pass  #224 (line in Coconut source)
    class _coconut_data_fields_PureCodec(_coconut_type_first_Codec, _coconut_data_tuple_PureCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #224 (line in Coconut source)
        __match_args__ = ('x',)  #224 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> 'PureCodec[_coconut.typing.Any, _coconut.typing.Any]':  #224 (line in Coconut source)
            raise _coconut.NotImplementedError()  #224 (line in Coconut source)
        @_coconut.property  #224 (line in Coconut source)
        def x(self) -> 'T.Any':  #224 (line in Coconut source)
            raise _coconut.NotImplementedError()  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    class _coconut_data_fields_PureCodec(_coconut.NamedTuple("PureCodec", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #224 (line in Coconut source)
        __slots__ = ()  #224 (line in Coconut source)
class PureCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_PureCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #224 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('x',)  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        x: T.Any  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #224 (line in Coconut source)
if TYPE_CHECKING:  #225 (line in Coconut source)
    class _coconut_data_tuple_ApCodec(_coconut.typing.Tuple[_coconut.typing.Union['Codec[T.Any, T.Any]', '_coconut_never_type_Codec'], 'Codec[T.Any, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #225 (line in Coconut source)
        pass  #225 (line in Coconut source)
    class _coconut_data_fields_ApCodec(_coconut_type_first_Codec, _coconut_data_tuple_ApCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #225 (line in Coconut source)
        __match_args__ = ('func', 'codec')  #225 (line in Coconut source)
        def __new__(cls, func: 'Codec[T.Any, T.Any]', codec: 'Codec[T.Any, T.Any]') -> 'ApCodec[_coconut.typing.Any, _coconut.typing.Any]':  #225 (line in Coconut source)
            raise _coconut.NotImplementedError()  #225 (line in Coconut source)
        @_coconut.property  #225 (line in Coconut source)
        def func(self) -> 'Codec[T.Any, T.Any]':  #225 (line in Coconut source)
            raise _coconut.NotImplementedError()  #225 (line in Coconut source)
        @_coconut.property  #225 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any, T.Any]':  #225 (line in Coconut source)
            raise _coconut.NotImplementedError()  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    class _coconut_data_fields_ApCodec(_coconut.NamedTuple("ApCodec", [("func", 'Codec[T.Any, T.Any]'), ("codec", 'Codec[T.Any, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #225 (line in Coconut source)
        __slots__ = ()  #225 (line in Coconut source)
class ApCodec(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_ApCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #225 (line in Coconut source)
    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('func', 'codec')  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        func: Codec[T.Any, T.Any]  #225 (line in Coconut source)
        codec: Codec[T.Any, T.Any]  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, codec,) = _coconut.data_field_getters(2)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'codec'))  #225 (line in Coconut source)
# (what Haskell's laziness is for: a type's own codec, which is only looked
#  at when something gets to it, since it can have itself inside)
if TYPE_CHECKING:  #228 (line in Coconut source)
    class _coconut_data_tuple_CodecOf(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[T.Any], Codec[T.Any, T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #228 (line in Coconut source)
        pass  #228 (line in Coconut source)
    class _coconut_data_fields_CodecOf(_coconut_type_first_Codec, _coconut_data_tuple_CodecOf[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #228 (line in Coconut source)
        __match_args__ = ('type_', 'find')  #228 (line in Coconut source)
        def __new__(cls, type_: 'T.Any', find: '_coconut.typing.Callable[[T.Any], Codec[T.Any, T.Any]]') -> 'CodecOf[_coconut.typing.Any, _coconut.typing.Any]':  #228 (line in Coconut source)
            raise _coconut.NotImplementedError()  #228 (line in Coconut source)
        @_coconut.property  #228 (line in Coconut source)
        def type_(self) -> 'T.Any':  #228 (line in Coconut source)
            raise _coconut.NotImplementedError()  #228 (line in Coconut source)
        @_coconut.property  #228 (line in Coconut source)
        def find(self) -> '_coconut.typing.Callable[[T.Any], Codec[T.Any, T.Any]]':  #228 (line in Coconut source)
            raise _coconut.NotImplementedError()  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    class _coconut_data_fields_CodecOf(_coconut.NamedTuple("CodecOf", [("type_", 'T.Any'), ("find", '_coconut.typing.Callable[[T.Any], Codec[T.Any, T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #228 (line in Coconut source)
        __slots__ = ()  #228 (line in Coconut source)
class CodecOf(_coconut_union_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut_data_fields_CodecOf[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.union_variant):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('type_', 'find')  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        type_: T.Any  #228 (line in Coconut source)
        find: _coconut.typing.Callable[[T.Any], Codec[T.Any, T.Any]]  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (type_, find,) = _coconut.data_field_getters(2)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('type_', 'find'))  #228 (line in Coconut source)

if TYPE_CHECKING:  #164 (line in Coconut source)
    _coconut_never_type_Codec: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_BoolCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_StringCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_IntegerCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_NumberCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_MapCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_ArrayOfCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_ObjectOfCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_EqCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_CommentCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_ReferenceCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_BimapCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_EitherCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_DiscriminatedUnionCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_RequiredKeyCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_OptionalKeyCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_OptionalKeyWithDefaultCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_OptionalKeyWithOmittedDefaultCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_PureCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_ApCodec[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_CodecOf[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #164 (line in Coconut source)
    Codec: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Codec, NullCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BoolCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], StringCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], IntegerCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], NumberCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], MapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ValueCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ArrayOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ObjectOfCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EqCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CommentCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ReferenceCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], BimapCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], EitherCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], DiscriminatedUnionCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], RequiredKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], OptionalKeyWithOmittedDefaultCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], PureCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], ApCodec[_coconut_typevar_I_0, _coconut_typevar_O_0], CodecOf[_coconut_typevar_I_0, _coconut_typevar_O_0]]  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    _coconut_union_Codec.__union_variants__ = (NullCodec, BoolCodec, StringCodec, IntegerCodec, NumberCodec, MapCodec, ValueCodec, ArrayOfCodec, ObjectOfCodec, EqCodec, CommentCodec, ReferenceCodec, BimapCodec, EitherCodec, DiscriminatedUnionCodec, RequiredKeyCodec, OptionalKeyCodec, OptionalKeyWithDefaultCodec, OptionalKeyWithOmittedDefaultCodec, PureCodec, ApCodec, CodecOf)  #164 (line in Coconut source)
    _coconut_union_Codec.__union__ = _coconut_union_Codec  #164 (line in Coconut source)
    Codec = _coconut_union_Codec  #164 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #247 (line in Coconut source)
if TYPE_CHECKING:  #247 (line in Coconut source)
    JSONCodec = _coconut.TypeAliasType("JSONCodec", 'Codec[_coconut_typevar_A_3, _coconut_typevar_A_3]', type_params=(_coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    JSONCodec = _coconut_type_alias('JSONCodec', 'Codec[_coconut_typevar_A_3, _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_A_3,))  #247 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #248 (line in Coconut source)
if TYPE_CHECKING:  #248 (line in Coconut source)
    JSONObjectCodec = _coconut.TypeAliasType("JSONObjectCodec", 'Codec[_coconut_typevar_A_4, _coconut_typevar_A_4]', type_params=(_coconut_typevar_A_4,))  # type: _coconut.typing.TypeAlias  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    JSONObjectCodec = _coconut_type_alias('JSONObjectCodec', 'Codec[_coconut_typevar_A_4, _coconut_typevar_A_4]', _coconut.globals(), None, None, (_coconut_typevar_A_4,))  #248 (line in Coconut source)

if TYPE_CHECKING:  #249 (line in Coconut source)
    _AnyCodec = _coconut.TypeAliasType("_AnyCodec", 'Codec[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    _AnyCodec = _coconut_type_alias('_AnyCodec', 'Codec[T.Any, T.Any]', _coconut.globals())  #249 (line in Coconut source)



@_coconut_tco  #252 (line in Coconut source)
def found(codec: _AnyCodec) -> _AnyCodec:  #252 (line in Coconut source)
    """The codec itself, if it's a type's own that hasn't been looked at yet."""  #253 (line in Coconut source)
    while True:  #252 (line in Coconut source)
        if (_coconut.isinstance)(codec, CodecOf):  #254 (line in Coconut source)
            try:  #254 (line in Coconut source)
                _coconut_tre_check_0 = found is _coconut_recursive_func_0  #254 (line in Coconut source)
            except _coconut.NameError:  #254 (line in Coconut source)
                _coconut_tre_check_0 = False  #254 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #254 (line in Coconut source)
                (codec,) = (codec.find(codec.type_),)  #254 (line in Coconut source)
                continue  #254 (line in Coconut source)
            else:  #254 (line in Coconut source)
                return _coconut_tail_call_of(found)(codec.find(codec.type_))  #254 (line in Coconut source)
        return codec  #254 (line in Coconut source)
        return None  #252 (line in Coconut source)


_coconut_recursive_func_0 = found  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(found)  #252 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def showCodecABit(codec: _AnyCodec) -> str:  #257 (line in Coconut source)
    """
    showCodecABit :: Codec context input output -> String
    -- what a codec is made of, except for functions
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(evalState(_shown(0, codec), frozenset()))("")  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCodecABit)  #257 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    _Shown = _coconut.TypeAliasType("_Shown", 'State[frozenset[str], ShowS]')  # type: _coconut.typing.TypeAlias  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    _Shown = _coconut_type_alias('_Shown', 'State[frozenset[str], ShowS]', _coconut.globals())  #265 (line in Coconut source)



@_coconut_tco  #268 (line in Coconut source)
def _constructor(d: int, name: str, *args: ShowS) -> ShowS:  #268 (line in Coconut source)
    return _coconut_tail_call_of(showParen)(d > 10, reduce((_coconut_back_compose), (  #269 (line in Coconut source)
        showString(name),  #270 (line in Coconut source)
        *(_coconut_forward_compose(arg, showString(" ")) for arg in args))))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _arg(x: T.Any) -> ShowS:  #275 (line in Coconut source)
    return _coconut_tail_call_of(showsPrec)(11, x)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #275 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _optional(x: T.Any) -> ShowS:  #278 (line in Coconut source)
    return _coconut_tail_call_of(_arg)(nothing if x is None else Just(x))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #278 (line in Coconut source)


def _around(  #281 (line in Coconut source)
    d: int,  #282 (line in Coconut source)
    name: str,  #283 (line in Coconut source)
    codec: _AnyCodec,  #284 (line in Coconut source)
    *args: ShowS,  #285 (line in Coconut source)
    after: _coconut.typing.Sequence[ShowS]=()  #286 (line in Coconut source)
    ) -> _Shown:  #287 (line in Coconut source)
    return (fmap)(lambda s: _constructor(d, name, *args, s, *after), _shown(11, codec))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #281 (line in Coconut source)


def _snoc(xs: T.Any, x: T.Any) -> T.Any:  #291 (line in Coconut source)
    return (*xs, x)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_snoc)  #291 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _seen(name: str) -> State[frozenset[str], bool]:  #294 (line in Coconut source)
    """Whether a ReferenceCodec's name has come up already."""  #295 (line in Coconut source)
    return _coconut_tail_call_of(State)(lambda names: (name in names, names))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seen)  #294 (line in Coconut source)


_HOLE = showString("_")  #299 (line in Coconut source)


if TYPE_CHECKING:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    def _shown(d: int, codec: _AnyCodec) -> _Shown:  #302 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #302 (line in Coconut source)
            if _coconut.isinstance(codec, CodecOf) or _coconut.isinstance(codec, NullCodec) or _coconut.isinstance(codec, ValueCodec) or _coconut.isinstance(codec, BoolCodec) or _coconut.isinstance(codec, StringCodec) or _coconut.isinstance(codec, IntegerCodec) or _coconut.isinstance(codec, NumberCodec) or _coconut.isinstance(codec, ArrayOfCodec) or _coconut.isinstance(codec, ObjectOfCodec) or _coconut.isinstance(codec, MapCodec) or _coconut.isinstance(codec, EqCodec) or _coconut.isinstance(codec, BimapCodec) or _coconut.isinstance(codec, CommentCodec) or _coconut.isinstance(codec, EitherCodec) or _coconut.isinstance(codec, ApCodec) or _coconut.isinstance(codec, PureCodec) or _coconut.isinstance(codec, ReferenceCodec) or _coconut.isinstance(codec, RequiredKeyCodec) or _coconut.isinstance(codec, OptionalKeyCodec) or _coconut.isinstance(codec, OptionalKeyWithDefaultCodec) or _coconut.isinstance(codec, OptionalKeyWithOmittedDefaultCodec) or _coconut.isinstance(codec, DiscriminatedUnionCodec):  #302 (line in Coconut source)
                pass  #302 (line in Coconut source)
            else:  #302 (line in Coconut source)
                _coconut.match_must_be_total(codec)  #302 (line in Coconut source)
        if _coconut.isinstance(codec, CodecOf):  #304 (line in Coconut source)
            _coconut_case_codec_0 = codec  #304 (line in Coconut source)
            return _shown(d, found(_coconut_case_codec_0))  #304 (line in Coconut source)
        if _coconut.isinstance(codec, NullCodec):  #305 (line in Coconut source)
            return pure(showString("NullCodec"))  #305 (line in Coconut source)
        if _coconut.isinstance(codec, ValueCodec):  #306 (line in Coconut source)
            return pure(showString("ValueCodec"))  #306 (line in Coconut source)
        if _coconut.isinstance(codec, BoolCodec):  #307 (line in Coconut source)
            _coconut_case_name_0 = codec.name  #307 (line in Coconut source)
            return pure(_constructor(d, "BoolCodec", _optional(_coconut_case_name_0)))  #307 (line in Coconut source)
        if _coconut.isinstance(codec, StringCodec):  #308 (line in Coconut source)
            _coconut_case_name_1 = codec.name  #308 (line in Coconut source)
            _coconut_case_bounds_0 = codec.bounds  #308 (line in Coconut source)
            return pure(  #308 (line in Coconut source)
                _constructor(d, "StringCodec", _optional(_coconut_case_name_1), _arg(_coconut_case_bounds_0)))  #309 (line in Coconut source)
        if _coconut.isinstance(codec, IntegerCodec):  #311 (line in Coconut source)
            _coconut_case_name_2 = codec.name  #311 (line in Coconut source)
            _coconut_case_bounds_1 = codec.bounds  #311 (line in Coconut source)
            return pure(  #311 (line in Coconut source)
                _constructor(d, "IntegerCodec", _optional(_coconut_case_name_2), _arg(_coconut_case_bounds_1)))  #312 (line in Coconut source)
        if _coconut.isinstance(codec, NumberCodec):  #314 (line in Coconut source)
            _coconut_case_name_3 = codec.name  #314 (line in Coconut source)
            _coconut_case_bounds_2 = codec.bounds  #314 (line in Coconut source)
            return pure(  #314 (line in Coconut source)
                _constructor(d, "NumberCodec", _optional(_coconut_case_name_3), _arg(_coconut_case_bounds_2)))  #315 (line in Coconut source)
        if _coconut.isinstance(codec, ArrayOfCodec):  #317 (line in Coconut source)
            _coconut_case_name_4 = codec.name  #317 (line in Coconut source)
            _coconut_case_c_0 = codec.codec  #317 (line in Coconut source)
            return _around(d, "ArrayOfCodec", _coconut_case_c_0, _optional(_coconut_case_name_4))  #317 (line in Coconut source)
        if _coconut.isinstance(codec, ObjectOfCodec):  #318 (line in Coconut source)
            _coconut_case_name_5 = codec.name  #318 (line in Coconut source)
            _coconut_case_c_1 = codec.codec  #318 (line in Coconut source)
            return _around(d, "ObjectOfCodec", _coconut_case_c_1, _optional(_coconut_case_name_5))  #318 (line in Coconut source)
        if _coconut.isinstance(codec, MapCodec):  #319 (line in Coconut source)
            _coconut_case_c_2 = codec.codec  #319 (line in Coconut source)
            return _around(d, "MapCodec", _coconut_case_c_2)  #319 (line in Coconut source)
        if _coconut.isinstance(codec, EqCodec):  #320 (line in Coconut source)
            value = codec.value  #320 (line in Coconut source)
            _coconut_case_c_3 = codec.codec  #320 (line in Coconut source)
            return _around(d, "EqCodec", _coconut_case_c_3, _arg(value))  #320 (line in Coconut source)
        if _coconut.isinstance(codec, BimapCodec):  #321 (line in Coconut source)
            _coconut_case_c_4 = codec.codec  #321 (line in Coconut source)
            return _around(d, "BimapCodec", _coconut_case_c_4, _HOLE, _HOLE)  #321 (line in Coconut source)
        if _coconut.isinstance(codec, CommentCodec):  #322 (line in Coconut source)
            comment = codec.comment  #322 (line in Coconut source)
            _coconut_case_c_5 = codec.codec  #322 (line in Coconut source)
            return _around(d, "CommentCodec", _coconut_case_c_5, _arg(comment))  #322 (line in Coconut source)
        if _coconut.isinstance(codec, EitherCodec):  #323 (line in Coconut source)
            union = codec.union  #323 (line in Coconut source)
            _coconut_case_c1_0 = codec.left  #323 (line in Coconut source)
            _coconut_case_c2_0 = codec.right  #323 (line in Coconut source)
            return _shown(11, _coconut_case_c1_0).__bind__(lambda s1: (  #323 (line in Coconut source)
                _around(d, "EitherCodec", _coconut_case_c2_0, _arg(union), s1)))  #324 (line in Coconut source)
        if _coconut.isinstance(codec, ApCodec):  #326 (line in Coconut source)
            _coconut_case_c1_1 = codec.func  #326 (line in Coconut source)
            _coconut_case_c2_1 = codec.codec  #326 (line in Coconut source)
            return _shown(11, _coconut_case_c1_1).__bind__(lambda s1: (  #326 (line in Coconut source)
                _around(d, "ApCodec", _coconut_case_c2_1, s1)))  #327 (line in Coconut source)
        if _coconut.isinstance(codec, PureCodec):  #329 (line in Coconut source)
            return pure(showString("PureCodec _"))  #329 (line in Coconut source)
        if _coconut.isinstance(codec, ReferenceCodec):  #330 (line in Coconut source)
            _coconut_case_name_6 = codec.name  #330 (line in Coconut source)
            _coconut_case_c_6 = codec.codec  #330 (line in Coconut source)
            return _seen(_coconut_case_name_6).__bind__(lambda known: (  #330 (line in Coconut source)
                pure(_constructor(d, "ReferenceCodec", _arg(_coconut_case_name_6))) if known  #331 (line in Coconut source)
                else modify((_coconut_complex_partial(_coconut.operator.or_, {1: {_coconut_case_name_6}}, 2, ()))).__bind__(lambda _: (  #332 (line in Coconut source)
                    _around(d, "ReferenceCodec", _coconut_case_c_6, _arg(_coconut_case_name_6))))))  #333 (line in Coconut source)
        if _coconut.isinstance(codec, RequiredKeyCodec):  #336 (line in Coconut source)
            _coconut_case_key_0 = codec.key  #336 (line in Coconut source)
            _coconut_case_c_7 = codec.codec  #336 (line in Coconut source)
            _coconut_case_doc_0 = codec.doc  #336 (line in Coconut source)
            return _around(  #336 (line in Coconut source)
                d, "RequiredKeyCodec", _coconut_case_c_7, _arg(_coconut_case_key_0), _optional(_coconut_case_doc_0))  #337 (line in Coconut source)
        if _coconut.isinstance(codec, OptionalKeyCodec):  #339 (line in Coconut source)
            _coconut_case_key_1 = codec.key  #339 (line in Coconut source)
            _coconut_case_c_8 = codec.codec  #339 (line in Coconut source)
            _coconut_case_doc_1 = codec.doc  #339 (line in Coconut source)
            return _around(  #339 (line in Coconut source)
                d, "OptionalKeyCodec", _coconut_case_c_8, _arg(_coconut_case_key_1), _optional(_coconut_case_doc_1))  #340 (line in Coconut source)
        if _coconut.isinstance(codec, OptionalKeyWithDefaultCodec):  #342 (line in Coconut source)
            _coconut_case_key_2 = codec.key  #342 (line in Coconut source)
            _coconut_case_c_9 = codec.codec  #342 (line in Coconut source)
            _coconut_case_doc_2 = codec.doc  #342 (line in Coconut source)
            return _around(  #342 (line in Coconut source)
                d, "OptionalKeyWithDefaultCodec", _coconut_case_c_9, _arg(_coconut_case_key_2), after=[_HOLE, _optional(_coconut_case_doc_2)])  #343 (line in Coconut source)
        if _coconut.isinstance(codec, OptionalKeyWithOmittedDefaultCodec):  #345 (line in Coconut source)
            _coconut_case_key_3 = codec.key  #345 (line in Coconut source)
            _coconut_case_c_10 = codec.codec  #345 (line in Coconut source)
            _coconut_case_doc_3 = codec.doc  #345 (line in Coconut source)
            return _around(  #345 (line in Coconut source)
                d,  #346 (line in Coconut source)
                "OptionalKeyWithOmittedDefaultCodec",  #347 (line in Coconut source)
                _coconut_case_c_10,  #348 (line in Coconut source)
                _arg(_coconut_case_key_3),  #349 (line in Coconut source)
                after=[_HOLE, _optional(_coconut_case_doc_3)])  #350 (line in Coconut source)
        if _coconut.isinstance(codec, DiscriminatedUnionCodec):  #352 (line in Coconut source)
            property_name = codec.propertyName  #352 (line in Coconut source)
            decoders = codec.decoders  #352 (line in Coconut source)
            return ((fmap)(  #353 (line in Coconut source)
                    lambda variants: _constructor(  #354 (line in Coconut source)
                        d,  #355 (line in Coconut source)
                        "DiscriminatedUnionCodec",  #356 (line in Coconut source)
                        _arg(property_name),  #357 (line in Coconut source)
                        _HOLE,  #358 (line in Coconut source)
                        _coconut_forward_compose(showString("]"), variants)),  #359 (line in Coconut source)
                reduce(_and_variant, decoders.items(), T.cast(_Shown, pure(showString("["))))))  #353 (line in Coconut source)


        raise _coconut.NotImplementedError  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    @_coconut_match_params('0 d, codec', {"d": 'int', "codec": '_AnyCodec', "return": '_Shown'})  #302 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)

        while True:  #302 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #302 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #302 (line in Coconut source)
            if not _coconut_match_check_3:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("codec" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #304 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("codec")  #304 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, CodecOf):  #304 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_25  #304 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_26  #304 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is CodecOf and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, CodecOf, 'CodecOf', 2)  #304 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #304 (line in Coconut source)
                            if not _coconut_match_kwargs:  #304 (line in Coconut source)
                                _coconut_match_check_3 = True  #304 (line in Coconut source)
                if _coconut_match_check_3:  #304 (line in Coconut source)
                    d = _coconut_match_set_name_d  #304 (line in Coconut source)
                    codec = _coconut_match_set_name_codec  #304 (line in Coconut source)

                    try:  #304 (line in Coconut source)
                        _coconut_tre_check_0 = _shown is _coconut_recursive_func_1  #304 (line in Coconut source)
                    except _coconut.NameError:  #304 (line in Coconut source)
                        _coconut_tre_check_0 = False  #304 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #304 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (d, found(codec),), {}  #304 (line in Coconut source)
                        continue  #304 (line in Coconut source)
                    else:  #304 (line in Coconut source)
                        return _coconut_tail_call_of(_shown)(d, found(codec))  #304 (line in Coconut source)


            if not _coconut_match_check_3:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
                if _coconut_match_args_len == 2:  #305 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #305 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, NullCodec):  #305 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is NullCodec and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, NullCodec, 'NullCodec', 0)  #305 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #305 (line in Coconut source)
                            if not _coconut_match_kwargs:  #305 (line in Coconut source)
                                _coconut_match_check_3 = True  #305 (line in Coconut source)
                if _coconut_match_check_3:  #305 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(showString("NullCodec"))  #305 (line in Coconut source)

            if not _coconut_match_check_3:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 2:  #306 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #306 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, ValueCodec):  #306 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is ValueCodec and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, ValueCodec, 'ValueCodec', 0)  #306 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #306 (line in Coconut source)
                            if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                _coconut_match_check_3 = True  #306 (line in Coconut source)
                if _coconut_match_check_3:  #306 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(showString("ValueCodec"))  #306 (line in Coconut source)

            if not _coconut_match_check_3:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #307 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #307 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #307 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, BoolCodec):  #307 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is BoolCodec and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, BoolCodec, 'BoolCodec', 1)  #307 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #307 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_33[0]  #307 (line in Coconut source)
                            if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                _coconut_match_check_3 = True  #307 (line in Coconut source)
                if _coconut_match_check_3:  #307 (line in Coconut source)
                    d = _coconut_match_set_name_d  #307 (line in Coconut source)
                    name = _coconut_match_set_name_name  #307 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(_constructor(d, "BoolCodec", _optional(name)))  #307 (line in Coconut source)

            if not _coconut_match_check_3:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #308 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #308 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #308 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, StringCodec):  #308 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is StringCodec and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, StringCodec, 'StringCodec', 2)  #308 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #308 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_35[0]  #308 (line in Coconut source)
                            _coconut_match_set_name_bounds = _coconut_match_temp_35[1]  #308 (line in Coconut source)
                            if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                _coconut_match_check_3 = True  #308 (line in Coconut source)
                if _coconut_match_check_3:  #308 (line in Coconut source)
                    d = _coconut_match_set_name_d  #308 (line in Coconut source)
                    name = _coconut_match_set_name_name  #308 (line in Coconut source)
                    bounds = _coconut_match_set_name_bounds  #308 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(  #308 (line in Coconut source)
                        _constructor(d, "StringCodec", _optional(name), _arg(bounds)))  #309 (line in Coconut source)

            if not _coconut_match_check_3:  #311 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #311 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #311 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, IntegerCodec):  #311 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is IntegerCodec and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, IntegerCodec, 'IntegerCodec', 2)  #311 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #311 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_37[0]  #311 (line in Coconut source)
                            _coconut_match_set_name_bounds = _coconut_match_temp_37[1]  #311 (line in Coconut source)
                            if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                _coconut_match_check_3 = True  #311 (line in Coconut source)
                if _coconut_match_check_3:  #311 (line in Coconut source)
                    d = _coconut_match_set_name_d  #311 (line in Coconut source)
                    name = _coconut_match_set_name_name  #311 (line in Coconut source)
                    bounds = _coconut_match_set_name_bounds  #311 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(  #311 (line in Coconut source)
                        _constructor(d, "IntegerCodec", _optional(name), _arg(bounds)))  #312 (line in Coconut source)

            if not _coconut_match_check_3:  #314 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #314 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #314 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1]  #314 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, NumberCodec):  #314 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is NumberCodec and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, NumberCodec, 'NumberCodec', 2)  #314 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #314 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_39[0]  #314 (line in Coconut source)
                            _coconut_match_set_name_bounds = _coconut_match_temp_39[1]  #314 (line in Coconut source)
                            if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                _coconut_match_check_3 = True  #314 (line in Coconut source)
                if _coconut_match_check_3:  #314 (line in Coconut source)
                    d = _coconut_match_set_name_d  #314 (line in Coconut source)
                    name = _coconut_match_set_name_name  #314 (line in Coconut source)
                    bounds = _coconut_match_set_name_bounds  #314 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(  #314 (line in Coconut source)
                        _constructor(d, "NumberCodec", _optional(name), _arg(bounds)))  #315 (line in Coconut source)

            if not _coconut_match_check_3:  #317 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #317 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #317 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1]  #317 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, ArrayOfCodec):  #317 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is ArrayOfCodec and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, ArrayOfCodec, 'ArrayOfCodec', 2)  #317 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #317 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_41[0]  #317 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_41[1]  #317 (line in Coconut source)
                            if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                _coconut_match_check_3 = True  #317 (line in Coconut source)
                if _coconut_match_check_3:  #317 (line in Coconut source)
                    d = _coconut_match_set_name_d  #317 (line in Coconut source)
                    name = _coconut_match_set_name_name  #317 (line in Coconut source)
                    c = _coconut_match_set_name_c  #317 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(d, "ArrayOfCodec", c, _optional(name))  #317 (line in Coconut source)

            if not _coconut_match_check_3:  #318 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #318 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #318 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1]  #318 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, ObjectOfCodec):  #318 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is ObjectOfCodec and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, ObjectOfCodec, 'ObjectOfCodec', 2)  #318 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #318 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_43[0]  #318 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_43[1]  #318 (line in Coconut source)
                            if not _coconut_match_kwargs:  #318 (line in Coconut source)
                                _coconut_match_check_3 = True  #318 (line in Coconut source)
                if _coconut_match_check_3:  #318 (line in Coconut source)
                    d = _coconut_match_set_name_d  #318 (line in Coconut source)
                    name = _coconut_match_set_name_name  #318 (line in Coconut source)
                    c = _coconut_match_set_name_c  #318 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(d, "ObjectOfCodec", c, _optional(name))  #318 (line in Coconut source)

            if not _coconut_match_check_3:  #319 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #319 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #319 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, MapCodec):  #319 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is MapCodec and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, MapCodec, 'MapCodec', 2)  #319 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #319 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_45[1]  #319 (line in Coconut source)
                            if not _coconut_match_kwargs:  #319 (line in Coconut source)
                                _coconut_match_check_3 = True  #319 (line in Coconut source)
                if _coconut_match_check_3:  #319 (line in Coconut source)
                    d = _coconut_match_set_name_d  #319 (line in Coconut source)
                    c = _coconut_match_set_name_c  #319 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(d, "MapCodec", c)  #319 (line in Coconut source)

            if not _coconut_match_check_3:  #320 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #320 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #320 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1]  #320 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, EqCodec):  #320 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is EqCodec and _coconut.len(_coconut_match_temp_46) == 2 else _coconut_match_data_fields(_coconut_match_temp_46, EqCodec, 'EqCodec', 2)  #320 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #320 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_47[0]  #320 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_47[1]  #320 (line in Coconut source)
                            if not _coconut_match_kwargs:  #320 (line in Coconut source)
                                _coconut_match_check_3 = True  #320 (line in Coconut source)
                if _coconut_match_check_3:  #320 (line in Coconut source)
                    d = _coconut_match_set_name_d  #320 (line in Coconut source)
                    value = _coconut_match_set_name_value  #320 (line in Coconut source)
                    c = _coconut_match_set_name_c  #320 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(d, "EqCodec", c, _arg(value))  #320 (line in Coconut source)

            if not _coconut_match_check_3:  #321 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #321 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #321 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1]  #321 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, BimapCodec):  #321 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is BimapCodec and _coconut.len(_coconut_match_temp_48) == 3 else _coconut_match_data_fields(_coconut_match_temp_48, BimapCodec, 'BimapCodec', 3)  #321 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #321 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_49[2]  #321 (line in Coconut source)
                            if not _coconut_match_kwargs:  #321 (line in Coconut source)
                                _coconut_match_check_3 = True  #321 (line in Coconut source)
                if _coconut_match_check_3:  #321 (line in Coconut source)
                    d = _coconut_match_set_name_d  #321 (line in Coconut source)
                    c = _coconut_match_set_name_c  #321 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(d, "BimapCodec", c, _HOLE, _HOLE)  #321 (line in Coconut source)

            if not _coconut_match_check_3:  #322 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #322 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #322 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1]  #322 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, CommentCodec):  #322 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is CommentCodec and _coconut.len(_coconut_match_temp_50) == 2 else _coconut_match_data_fields(_coconut_match_temp_50, CommentCodec, 'CommentCodec', 2)  #322 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #322 (line in Coconut source)
                            _coconut_match_set_name_comment = _coconut_match_temp_51[0]  #322 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_51[1]  #322 (line in Coconut source)
                            if not _coconut_match_kwargs:  #322 (line in Coconut source)
                                _coconut_match_check_3 = True  #322 (line in Coconut source)
                if _coconut_match_check_3:  #322 (line in Coconut source)
                    d = _coconut_match_set_name_d  #322 (line in Coconut source)
                    comment = _coconut_match_set_name_comment  #322 (line in Coconut source)
                    c = _coconut_match_set_name_c  #322 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(d, "CommentCodec", c, _arg(comment))  #322 (line in Coconut source)

            if not _coconut_match_check_3:  #323 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #323 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1]  #323 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, EitherCodec):  #323 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is EitherCodec and _coconut.len(_coconut_match_temp_52) == 3 else _coconut_match_data_fields(_coconut_match_temp_52, EitherCodec, 'EitherCodec', 3)  #323 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #323 (line in Coconut source)
                            _coconut_match_set_name_union = _coconut_match_temp_53[0]  #323 (line in Coconut source)
                            _coconut_match_set_name_c1 = _coconut_match_temp_53[1]  #323 (line in Coconut source)
                            _coconut_match_set_name_c2 = _coconut_match_temp_53[2]  #323 (line in Coconut source)
                            if not _coconut_match_kwargs:  #323 (line in Coconut source)
                                _coconut_match_check_3 = True  #323 (line in Coconut source)
                if _coconut_match_check_3:  #323 (line in Coconut source)
                    d = _coconut_match_set_name_d  #323 (line in Coconut source)
                    union = _coconut_match_set_name_union  #323 (line in Coconut source)
                    c1 = _coconut_match_set_name_c1  #323 (line in Coconut source)
                    c2 = _coconut_match_set_name_c2  #323 (line in Coconut source)

                    return _coconut_tail_call_of(_shown(11, c1).__bind__)(lambda s1: (  #323 (line in Coconut source)
                        _around(d, "EitherCodec", c2, _arg(union), s1)))  #324 (line in Coconut source)

            if not _coconut_match_check_3:  #326 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #326 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #326 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #326 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1]  #326 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, ApCodec):  #326 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is ApCodec and _coconut.len(_coconut_match_temp_54) == 2 else _coconut_match_data_fields(_coconut_match_temp_54, ApCodec, 'ApCodec', 2)  #326 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #326 (line in Coconut source)
                            _coconut_match_set_name_c1 = _coconut_match_temp_55[0]  #326 (line in Coconut source)
                            _coconut_match_set_name_c2 = _coconut_match_temp_55[1]  #326 (line in Coconut source)
                            if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                _coconut_match_check_3 = True  #326 (line in Coconut source)
                if _coconut_match_check_3:  #326 (line in Coconut source)
                    d = _coconut_match_set_name_d  #326 (line in Coconut source)
                    c1 = _coconut_match_set_name_c1  #326 (line in Coconut source)
                    c2 = _coconut_match_set_name_c2  #326 (line in Coconut source)

                    return _coconut_tail_call_of(_shown(11, c1).__bind__)(lambda s1: (  #326 (line in Coconut source)
                        _around(d, "ApCodec", c2, s1)))  #327 (line in Coconut source)

            if not _coconut_match_check_3:  #329 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
                if _coconut_match_args_len == 2:  #329 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1]  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, PureCodec):  #329 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is PureCodec and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, PureCodec, 'PureCodec', 1)  #329 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #329 (line in Coconut source)
                            if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                _coconut_match_check_3 = True  #329 (line in Coconut source)
                if _coconut_match_check_3:  #329 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(showString("PureCodec _"))  #329 (line in Coconut source)

            if not _coconut_match_check_3:  #330 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #330 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #330 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #330 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1]  #330 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, ReferenceCodec):  #330 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is ReferenceCodec and _coconut.len(_coconut_match_temp_58) == 2 else _coconut_match_data_fields(_coconut_match_temp_58, ReferenceCodec, 'ReferenceCodec', 2)  #330 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #330 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_59[0]  #330 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_59[1]  #330 (line in Coconut source)
                            if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                _coconut_match_check_3 = True  #330 (line in Coconut source)
                if _coconut_match_check_3:  #330 (line in Coconut source)
                    d = _coconut_match_set_name_d  #330 (line in Coconut source)
                    name = _coconut_match_set_name_name  #330 (line in Coconut source)
                    c = _coconut_match_set_name_c  #330 (line in Coconut source)

                    return _coconut_tail_call_of(_seen(name).__bind__)(lambda known: (  #330 (line in Coconut source)
                        pure(_constructor(d, "ReferenceCodec", _arg(name))) if known  #331 (line in Coconut source)
                        else modify((_coconut_complex_partial(_coconut.operator.or_, {1: {name}}, 2, ()))).__bind__(lambda _: (  #332 (line in Coconut source)
                            _around(d, "ReferenceCodec", c, _arg(name))))))  #333 (line in Coconut source)

            if not _coconut_match_check_3:  #336 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #336 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #336 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #336 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1]  #336 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, RequiredKeyCodec):  #336 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is RequiredKeyCodec and _coconut.len(_coconut_match_temp_60) == 3 else _coconut_match_data_fields(_coconut_match_temp_60, RequiredKeyCodec, 'RequiredKeyCodec', 3)  #336 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #336 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_61[0]  #336 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_61[1]  #336 (line in Coconut source)
                            _coconut_match_set_name_doc = _coconut_match_temp_61[2]  #336 (line in Coconut source)
                            if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                _coconut_match_check_3 = True  #336 (line in Coconut source)
                if _coconut_match_check_3:  #336 (line in Coconut source)
                    d = _coconut_match_set_name_d  #336 (line in Coconut source)
                    key = _coconut_match_set_name_key  #336 (line in Coconut source)
                    c = _coconut_match_set_name_c  #336 (line in Coconut source)
                    doc = _coconut_match_set_name_doc  #336 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(  #336 (line in Coconut source)
                        d, "RequiredKeyCodec", c, _arg(key), _optional(doc))  #337 (line in Coconut source)

            if not _coconut_match_check_3:  #339 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #339 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #339 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #339 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1]  #339 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, OptionalKeyCodec):  #339 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is OptionalKeyCodec and _coconut.len(_coconut_match_temp_62) == 3 else _coconut_match_data_fields(_coconut_match_temp_62, OptionalKeyCodec, 'OptionalKeyCodec', 3)  #339 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #339 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_63[0]  #339 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_63[1]  #339 (line in Coconut source)
                            _coconut_match_set_name_doc = _coconut_match_temp_63[2]  #339 (line in Coconut source)
                            if not _coconut_match_kwargs:  #339 (line in Coconut source)
                                _coconut_match_check_3 = True  #339 (line in Coconut source)
                if _coconut_match_check_3:  #339 (line in Coconut source)
                    d = _coconut_match_set_name_d  #339 (line in Coconut source)
                    key = _coconut_match_set_name_key  #339 (line in Coconut source)
                    c = _coconut_match_set_name_c  #339 (line in Coconut source)
                    doc = _coconut_match_set_name_doc  #339 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(  #339 (line in Coconut source)
                        d, "OptionalKeyCodec", c, _arg(key), _optional(doc))  #340 (line in Coconut source)

            if not _coconut_match_check_3:  #342 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #342 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #342 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1]  #342 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, OptionalKeyWithDefaultCodec):  #342 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is OptionalKeyWithDefaultCodec and _coconut.len(_coconut_match_temp_64) == 4 else _coconut_match_data_fields(_coconut_match_temp_64, OptionalKeyWithDefaultCodec, 'OptionalKeyWithDefaultCodec', 4)  #342 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #342 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_65[0]  #342 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_65[1]  #342 (line in Coconut source)
                            _coconut_match_set_name_doc = _coconut_match_temp_65[3]  #342 (line in Coconut source)
                            if not _coconut_match_kwargs:  #342 (line in Coconut source)
                                _coconut_match_check_3 = True  #342 (line in Coconut source)
                if _coconut_match_check_3:  #342 (line in Coconut source)
                    d = _coconut_match_set_name_d  #342 (line in Coconut source)
                    key = _coconut_match_set_name_key  #342 (line in Coconut source)
                    c = _coconut_match_set_name_c  #342 (line in Coconut source)
                    doc = _coconut_match_set_name_doc  #342 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(  #342 (line in Coconut source)
                        d, "OptionalKeyWithDefaultCodec", c, _arg(key), after=[_HOLE, _optional(doc)])  #343 (line in Coconut source)

            if not _coconut_match_check_3:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #345 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #345 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #345 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[1]  #345 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, OptionalKeyWithOmittedDefaultCodec):  #345 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is OptionalKeyWithOmittedDefaultCodec and _coconut.len(_coconut_match_temp_66) == 4 else _coconut_match_data_fields(_coconut_match_temp_66, OptionalKeyWithOmittedDefaultCodec, 'OptionalKeyWithOmittedDefaultCodec', 4)  #345 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #345 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_67[0]  #345 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_67[1]  #345 (line in Coconut source)
                            _coconut_match_set_name_doc = _coconut_match_temp_67[3]  #345 (line in Coconut source)
                            if not _coconut_match_kwargs:  #345 (line in Coconut source)
                                _coconut_match_check_3 = True  #345 (line in Coconut source)
                if _coconut_match_check_3:  #345 (line in Coconut source)
                    d = _coconut_match_set_name_d  #345 (line in Coconut source)
                    key = _coconut_match_set_name_key  #345 (line in Coconut source)
                    c = _coconut_match_set_name_c  #345 (line in Coconut source)
                    doc = _coconut_match_set_name_doc  #345 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(  #345 (line in Coconut source)
                        d,  #346 (line in Coconut source)
                        "OptionalKeyWithOmittedDefaultCodec",  #347 (line in Coconut source)
                        c,  #348 (line in Coconut source)
                        _arg(key),  #349 (line in Coconut source)
                        after=[_HOLE, _optional(doc)])  #350 (line in Coconut source)

            if not _coconut_match_check_3:  #352 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #352 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #352 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #352 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1]  #352 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, DiscriminatedUnionCodec):  #352 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is DiscriminatedUnionCodec and _coconut.len(_coconut_match_temp_68) == 3 else _coconut_match_data_fields(_coconut_match_temp_68, DiscriminatedUnionCodec, 'DiscriminatedUnionCodec', 3)  #352 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #352 (line in Coconut source)
                            _coconut_match_set_name_property_name = _coconut_match_temp_69[0]  #352 (line in Coconut source)
                            _coconut_match_set_name_decoders = _coconut_match_temp_69[2]  #352 (line in Coconut source)
                            if not _coconut_match_kwargs:  #352 (line in Coconut source)
                                _coconut_match_check_3 = True  #352 (line in Coconut source)
                if _coconut_match_check_3:  #352 (line in Coconut source)
                    d = _coconut_match_set_name_d  #352 (line in Coconut source)
                    property_name = _coconut_match_set_name_property_name  #352 (line in Coconut source)
                    decoders = _coconut_match_set_name_decoders  #352 (line in Coconut source)

                    return ((fmap)(  #353 (line in Coconut source)
                            lambda variants: _constructor(  #354 (line in Coconut source)
                                d,  #355 (line in Coconut source)
                                "DiscriminatedUnionCodec",  #356 (line in Coconut source)
                                _arg(property_name),  #357 (line in Coconut source)
                                _HOLE,  #358 (line in Coconut source)
                                _coconut_forward_compose(showString("]"), variants)),  #359 (line in Coconut source)
                        reduce(_and_variant, decoders.items(), T.cast(_Shown, pure(showString("["))))))  #353 (line in Coconut source)



            if _coconut_match_check_3 is False:  #302 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
            return None  #302 (line in Coconut source)

    _coconut_recursive_func_1 = _shown  #302 (line in Coconut source)



@_coconut_tco  #365 (line in Coconut source)
def _and_variant(before: _Shown, variant: (_coconut.typing.Tuple[str, (_coconut.typing.Tuple[str, _AnyCodec])])) -> _Shown:  #365 (line in Coconut source)
    _coconut_where_name_0, (_coconut_where___0, _coconut_where_codec_0) = variant  #370 (line in Coconut source)


    # Changing what's read and written:


    return _coconut_tail_call_of(before.__bind__)(lambda s: (fmap)(lambda one:  #366 (line in Coconut source)
        (_coconut_forward_compose(showParen(True, _coconut_forward_compose(one, showString(", "), _arg(_coconut_where_name_0))),  #368 (line in Coconut source)
        (lambda x: s("") + ("" if s("") == "[" else ", ") + x))),  #367 (line in Coconut source)
        _shown(11, _coconut_where_codec_0)))  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_variant)  #365 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #376 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #376 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def rmapCodec(func: _coconut.typing.Callable[[_coconut_typevar_O_1], _coconut_typevar_B_3], codec: Codec[_coconut_typevar_I_1, _coconut_typevar_O_1]) -> Codec[_coconut_typevar_I_1, _coconut_typevar_B_3]:  #376 (line in Coconut source)
    """
    rmapCodec :: (oldOutput -> newOutput) -> Codec context input oldOutput -> Codec context input newOutput
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(func, ident, codec)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmapCodec)  #376 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #383 (line in Coconut source)
_coconut_typevar_J_1 = _coconut.typing.TypeVar("_coconut_typevar_J_1", infer_variance=True)  #383 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #386 (line in Coconut source)
def lmapCodec(func: _coconut.typing.Callable[[_coconut_typevar_J_1], _coconut_typevar_I_2], codec: Codec[_coconut_typevar_I_2, _coconut_typevar_O_2]) -> Codec[_coconut_typevar_J_1, _coconut_typevar_O_2]:  #383 (line in Coconut source)
    """
    lmapCodec :: (newInput -> oldInput) -> Codec context oldInput output -> Codec context newInput output
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(ident, func, codec)  #387 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmapCodec)  #383 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _coconut_op_U3d_U2e(codec: T.Any, func: T.Any) -> Codec[T.Any, T.Any]:  #393 (line in Coconut source)
    """
    (.=) :: ObjectCodec oldInput output -> (newInput -> oldInput) -> ObjectCodec newInput output
    -- where to get what a field's codec writes, as in
    --  requiredField("name", str) =. .name (.= is one of Coconut's own
    --  operators)
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(lmapCodec)(func, codec)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U2e)  #393 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #403 (line in Coconut source)
_coconut_typevar_J_2 = _coconut.typing.TypeVar("_coconut_typevar_J_2", infer_variance=True)  #403 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #403 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def dimapCodec(  #403 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_O_3], _coconut_typevar_B_4],  #404 (line in Coconut source)
    getter: _coconut.typing.Callable[[_coconut_typevar_J_2], _coconut_typevar_I_3],  #405 (line in Coconut source)
    codec: Codec[_coconut_typevar_I_3, _coconut_typevar_O_3]  #406 (line in Coconut source)
    ) -> Codec[_coconut_typevar_J_2, _coconut_typevar_B_4]:  #407 (line in Coconut source)
    """
    dimapCodec :: (oldOutput -> newOutput) -> (newInput -> oldInput) -> Codec context oldInput oldOutput -> Codec context newInput newOutput
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(bimapCodec)(_coconut_base_compose(func, (Right, 0, False)), getter, codec)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimapCodec)  #403 (line in Coconut source)


if TYPE_CHECKING:  #414 (line in Coconut source)
    _coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #414 (line in Coconut source)
    _coconut_typevar_J_3 = _coconut.typing.TypeVar("_coconut_typevar_J_3", infer_variance=True)  #414 (line in Coconut source)
    _coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #414 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #414 (line in Coconut source)
    def bimapCodec(func: _coconut.typing.Callable[[_coconut_typevar_O_4], Either[str, _coconut_typevar_B_5]], getter: _coconut.typing.Callable[[_coconut_typevar_J_3], _coconut_typevar_I_4], codec: Codec[_coconut_typevar_I_4, _coconut_typevar_O_4]) -> Codec[_coconut_typevar_J_3, _coconut_typevar_B_5]:  #414 (line in Coconut source)
        """
    bimapCodec :: (oldOutput -> Either String newOutput) -> (newInput -> oldInput) -> Codec context oldInput oldOutput -> Codec context newInput newOutput
    -- with a function that can fail for reading
    """  #414 (line in Coconut source)

        if _coconut.isinstance(codec, BimapCodec):  #424 (line in Coconut source)
            reading = codec.reading  #424 (line in Coconut source)
            writing = codec.writing  #424 (line in Coconut source)
            _coconut_case_codec_1 = codec.codec  #424 (line in Coconut source)
            return BimapCodec(_coconut_base_compose(reading, (_coconut.operator.methodcaller("__bind__", func), 0, False)), _coconut_base_compose(getter, (writing, 0, False)), _coconut_case_codec_1)  #424 (line in Coconut source)
        return BimapCodec(func, getter, codec)  #427 (line in Coconut source)


else:  #414 (line in Coconut source)
    @_coconut_match_params('0 func, getter, codec')  #414 (line in Coconut source)
    def bimapCodec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #414 (line in Coconut source)
        """
    bimapCodec :: (oldOutput -> Either String newOutput) -> (newInput -> oldInput) -> Codec context oldInput oldOutput -> Codec context newInput newOutput
    -- with a function that can fail for reading
    """  #414 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #414 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #414 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #414 (line in Coconut source)
        if not _coconut_match_check_4:  #424 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("getter" not in _coconut_match_kwargs):  #424 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #424 (line in Coconut source)
                _coconut_match_set_name_getter = _coconut_match_args[1]  #424 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2]  #424 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, BimapCodec):  #424 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is BimapCodec and _coconut.len(_coconut_match_temp_70) == 3 else _coconut_match_data_fields(_coconut_match_temp_70, BimapCodec, 'BimapCodec', 3)  #424 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #424 (line in Coconut source)
                        _coconut_match_set_name_reading = _coconut_match_temp_71[0]  #424 (line in Coconut source)
                        _coconut_match_set_name_writing = _coconut_match_temp_71[1]  #424 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_71[2]  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_4 = True  #424 (line in Coconut source)
            if _coconut_match_check_4:  #424 (line in Coconut source)
                func = _coconut_match_set_name_func  #424 (line in Coconut source)
                getter = _coconut_match_set_name_getter  #424 (line in Coconut source)
                reading = _coconut_match_set_name_reading  #424 (line in Coconut source)
                writing = _coconut_match_set_name_writing  #424 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #424 (line in Coconut source)

                return BimapCodec(_coconut_base_compose(reading, (_coconut.operator.methodcaller("__bind__", func), 0, False)), _coconut_base_compose(getter, (writing, 0, False))  #424 (line in Coconut source)
                    , codec)  #425 (line in Coconut source)

        if not _coconut_match_check_4:  #427 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("getter" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("codec" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #427 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("getter")  #427 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("codec")  #427 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_72  #427 (line in Coconut source)
                _coconut_match_set_name_getter = _coconut_match_temp_73  #427 (line in Coconut source)
                _coconut_match_set_name_codec = _coconut_match_temp_74  #427 (line in Coconut source)
                if not _coconut_match_kwargs:  #427 (line in Coconut source)
                    _coconut_match_check_4 = True  #427 (line in Coconut source)
            if _coconut_match_check_4:  #427 (line in Coconut source)
                func = _coconut_match_set_name_func  #427 (line in Coconut source)
                getter = _coconut_match_set_name_getter  #427 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #427 (line in Coconut source)

                return BimapCodec(func, getter, codec)  #427 (line in Coconut source)



        if _coconut_match_check_4 is False:  #414 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bimapCodec[I, J, O, B]', _coconut_match_args, _coconut_match_kwargs)  #414 (line in Coconut source)




_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #430 (line in Coconut source)

def pureCodec(x: _coconut_typevar_O_5) -> Codec[T.Any, _coconut_typevar_O_5]:  #430 (line in Coconut source)
    """
    pureCodec :: output -> ObjectCodec input output
    -- no fields at all
    """  #434 (line in Coconut source)
    return PureCodec(x)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureCodec)  #430 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #438 (line in Coconut source)

def apCodec(func: Codec[_coconut_typevar_I_5, T.Any], codec: Codec[_coconut_typevar_I_5, T.Any]) -> Codec[_coconut_typevar_I_5, T.Any]:  #438 (line in Coconut source)
    """
    apCodec :: ObjectCodec input (output -> newOutput) -> ObjectCodec input output -> ObjectCodec input newOutput
    """  #441 (line in Coconut source)
    return ApCodec(func, codec)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apCodec)  #438 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #445 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def record(make: _coconut.typing.Callable[..., _coconut_typevar_A_5], *codecs: T.Any) -> JSONObjectCodec[_coconut_typevar_A_5]:  #445 (line in Coconut source)
    """
    The codec of a data type, from one for each of its fields, in order:

        record(Person, requiredField("name", str), requiredField("age", int))

    which is this, in Haskell:

        Person <$> requiredField "name" .= name <*> requiredField "age" .= age
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(fields)(make, *((_coconut_op_U3d_U2e)(  #455 (line in Coconut source)
        codec, _coconut_partial(_nth, i))  #456 (line in Coconut source)
        for i, codec in enumerate(codecs)))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #445 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def _nth(i: int, x: T.Any) -> T.Any:  #461 (line in Coconut source)
    return _coconut_tail_call_of(tuple.__getitem__)(x, i)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nth)  #461 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #464 (line in Coconut source)

def fields(make: _coconut.typing.Callable[..., _coconut_typevar_A_6], *codecs: T.Any) -> Codec[T.Any, _coconut_typevar_A_6]:  #464 (line in Coconut source)
    """
    What make gives when it's called with what each of the codecs reads, as
    Haskell's make <$> codec1 <*> codec2 <*> ... does. (=.) says what to write.
    """  #468 (line in Coconut source)
    return reduce(  #469 (line in Coconut source)
        apCodec, codecs[1:], rmapCodec(_taking(make, len(codecs)), codecs[0])  #470 (line in Coconut source)
        ) if codecs else PureCodec(make())  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fields)  #464 (line in Coconut source)


def _taking(make: _coconut.typing.Callable[..., T.Any], n: int, *got: T.Any) -> T.Any:  #474 (line in Coconut source)
    """make, which takes n more arguments, one at a time."""  #475 (line in Coconut source)
    return lambda x: make(*got, x) if n == 1 else _taking(make, n - 1, *got, x)  #476 (line in Coconut source)


# One of several things:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taking)  #474 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_J_4 = _coconut.typing.TypeVar("_coconut_typevar_J_4", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #482 (line in Coconut source)

@_coconut_tco  #488 (line in Coconut source)
def eitherCodec(  #482 (line in Coconut source)
    left: Codec[_coconut_typevar_I_6, _coconut_typevar_O_6],  #483 (line in Coconut source)
    right: Codec[_coconut_typevar_J_4, _coconut_typevar_B_6]  #484 (line in Coconut source)
    ) -> Codec[Either[_coconut_typevar_I_6, _coconut_typevar_J_4], Either[_coconut_typevar_O_6, _coconut_typevar_B_6]]:  #485 (line in Coconut source)
    """
    eitherCodec :: Codec context input1 output1 -> Codec context input2 output2 -> Codec context (Either input1 input2) (Either output1 output2)
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(possiblyJointEitherCodec)(left, right)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherCodec)  #482 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #492 (line in Coconut source)
_coconut_typevar_J_5 = _coconut.typing.TypeVar("_coconut_typevar_J_5", infer_variance=True)  #492 (line in Coconut source)
_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #492 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #492 (line in Coconut source)

def possiblyJointEitherCodec(  #492 (line in Coconut source)
    left: Codec[_coconut_typevar_I_7, _coconut_typevar_O_7],  #493 (line in Coconut source)
    right: Codec[_coconut_typevar_J_5, _coconut_typevar_B_7]  #494 (line in Coconut source)
    ) -> Codec[Either[_coconut_typevar_I_7, _coconut_typevar_J_5], Either[_coconut_typevar_O_7, _coconut_typevar_B_7]]:  #495 (line in Coconut source)
    """
    possiblyJointEitherCodec :: Codec context input1 output1 -> Codec context input2 output2 -> Codec context (Either input1 input2) (Either output1 output2)
    -- reads with left if it can, and otherwise with right
    """  #499 (line in Coconut source)
    return EitherCodec(PossiblyJointUnion(), left, right)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(possiblyJointEitherCodec)  #492 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #503 (line in Coconut source)
_coconut_typevar_J_6 = _coconut.typing.TypeVar("_coconut_typevar_J_6", infer_variance=True)  #503 (line in Coconut source)
_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #503 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #503 (line in Coconut source)

def disjointEitherCodec(  #503 (line in Coconut source)
    left: Codec[_coconut_typevar_I_8, _coconut_typevar_O_8],  #504 (line in Coconut source)
    right: Codec[_coconut_typevar_J_6, _coconut_typevar_B_8]  #505 (line in Coconut source)
    ) -> Codec[Either[_coconut_typevar_I_8, _coconut_typevar_J_6], Either[_coconut_typevar_O_8, _coconut_typevar_B_8]]:  #506 (line in Coconut source)
    """
    disjointEitherCodec :: Codec context input1 output1 -> Codec context input2 output2 -> Codec context (Either input1 input2) (Either output1 output2)
    -- fails if both can read something
    """  #510 (line in Coconut source)
    return EitherCodec(DisjointUnion(), left, right)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointEitherCodec)  #503 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #514 (line in Coconut source)
_coconut_typevar_O_9 = _coconut.typing.TypeVar("_coconut_typevar_O_9", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #518 (line in Coconut source)
def maybeCodec(codec: Codec[_coconut_typevar_I_9, _coconut_typevar_O_9]) -> Codec[Maybe[_coconut_typevar_I_9], Maybe[_coconut_typevar_O_9]]:  #514 (line in Coconut source)
    """
    maybeCodec :: ValueCodec input output -> ValueCodec (Maybe input) (Maybe output)
    -- null for Nothing
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(  #519 (line in Coconut source)
        _without_null,  #520 (line in Coconut source)
        _or_null,  #521 (line in Coconut source)
        possiblyJointEitherCodec(nullCodec, codec))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeCodec)  #514 (line in Coconut source)


if TYPE_CHECKING:  #526 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    def _without_null(x: Either[T.Any, _coconut_typevar_A_7]) -> Maybe[_coconut_typevar_A_7]:  #526 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #526 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #526 (line in Coconut source)
                pass  #526 (line in Coconut source)
            else:  #526 (line in Coconut source)
                _coconut.match_must_be_total(x)  #526 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #528 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #529 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #528 (line in Coconut source)
            return nothing  #528 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #529 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #529 (line in Coconut source)
            return Just(_coconut_case_x_0)  #529 (line in Coconut source)


        raise _coconut.NotImplementedError  #526 (line in Coconut source)
else:  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    @_coconut_match_params('1 x')  #526 (line in Coconut source)
    def _without_null(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #526 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #526 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #526 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #526 (line in Coconut source)
        if not _coconut_match_check_5:  #528 (line in Coconut source)
            if _coconut_match_args_len == 1:  #528 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0]  #528 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_75, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #528 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, Left, 'Left', 1)  # type: _coconut_matched_fields  #528 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #528 (line in Coconut source)
                        if not _coconut_match_kwargs:  #528 (line in Coconut source)
                            _coconut_match_check_5 = True  #528 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #528 (line in Coconut source)
                        _coconut_match_check_5 = None  #528 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_75, Left, 'Left', 1, ())  #528 (line in Coconut source)
            if _coconut_match_check_5:  #528 (line in Coconut source)

                return nothing  #528 (line in Coconut source)

        if not _coconut_match_check_5:  #529 (line in Coconut source)
            if _coconut_match_args_len == 1:  #529 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #529 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #529 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, Right, 'Right', 1)  # type: _coconut_matched_fields  #529 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #529 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_78[0]  #529 (line in Coconut source)
                        if not _coconut_match_kwargs:  #529 (line in Coconut source)
                            _coconut_match_check_5 = True  #529 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_78 is None:  #529 (line in Coconut source)
                        _coconut_match_check_5 = None  #529 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_77, Right, 'Right', 1, ())  #529 (line in Coconut source)
            if _coconut_match_check_5:  #529 (line in Coconut source)
                x = _coconut_match_set_name_x  #529 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #529 (line in Coconut source)



        if not _coconut_match_check_5:  #526 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_null[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_0)  #526 (line in Coconut source)




if TYPE_CHECKING:  #532 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def _or_null(x: Maybe[_coconut_typevar_A_8]) -> Either[Unit, _coconut_typevar_A_8]:  #532 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #532 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #532 (line in Coconut source)
                pass  #532 (line in Coconut source)
            else:  #532 (line in Coconut source)
                _coconut.match_must_be_total(x)  #532 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #534 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #535 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #534 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #534 (line in Coconut source)
            return Left(())  #534 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #535 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #535 (line in Coconut source)
            return Right(_coconut_case_x_1)  #535 (line in Coconut source)


        raise _coconut.NotImplementedError  #532 (line in Coconut source)
else:  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    @_coconut_match_params('1 x')  #532 (line in Coconut source)
    def _or_null(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #532 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #532 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #532 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #532 (line in Coconut source)
        if not _coconut_match_check_6:  #534 (line in Coconut source)
            if _coconut_match_args_len == 1:  #534 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #534 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #534 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #534 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #534 (line in Coconut source)
                        if not _coconut_match_kwargs:  #534 (line in Coconut source)
                            _coconut_match_check_6 = True  #534 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #534 (line in Coconut source)
                        _coconut_match_check_6 = None  #534 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_79, Nothing, 'Nothing', 0, ())  #534 (line in Coconut source)
            if _coconut_match_check_6:  #534 (line in Coconut source)

                return _coconut_tail_call_of(Left)(())  #534 (line in Coconut source)

        if not _coconut_match_check_6:  #535 (line in Coconut source)
            if _coconut_match_args_len == 1:  #535 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #535 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #535 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, Just, 'Just', 1)  # type: _coconut_matched_fields  #535 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #535 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_82[0]  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_6 = True  #535 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_82 is None:  #535 (line in Coconut source)
                        _coconut_match_check_6 = None  #535 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_81, Just, 'Just', 1, ())  #535 (line in Coconut source)
            if _coconut_match_check_6:  #535 (line in Coconut source)
                x = _coconut_match_set_name_x  #535 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #535 (line in Coconut source)



        if not _coconut_match_check_6:  #532 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_null[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_1)  #532 (line in Coconut source)




_coconut_typevar_I_10 = _coconut.typing.TypeVar("_coconut_typevar_I_10", infer_variance=True)  #538 (line in Coconut source)
_coconut_typevar_O_10 = _coconut.typing.TypeVar("_coconut_typevar_O_10", infer_variance=True)  #538 (line in Coconut source)

@_coconut_tco  #539 (line in Coconut source)
def optionalCodec(codec: Codec[_coconut_typevar_I_10, _coconut_typevar_O_10]) -> Codec[_coconut.typing.Optional[_coconut_typevar_I_10], _coconut.typing.Optional[_coconut_typevar_O_10]]:  #538 (line in Coconut source)
    """maybeCodec, with None for Nothing."""  #539 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(  #540 (line in Coconut source)
        lambda x: x.x if (isinstance)(x, Right) else None,  #541 (line in Coconut source)
        lambda x: Left(()) if x is None else Right(x),  #542 (line in Coconut source)
        possiblyJointEitherCodec(nullCodec, codec))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalCodec)  #538 (line in Coconut source)


_coconut_typevar_I_11 = _coconut.typing.TypeVar("_coconut_typevar_I_11", infer_variance=True)  #547 (line in Coconut source)

@_coconut_tco  #555 (line in Coconut source)
def matchChoiceCodec(  #547 (line in Coconut source)
    c1: _AnyCodec,  #548 (line in Coconut source)
    c2: _AnyCodec,  #549 (line in Coconut source)
    choose: _coconut.typing.Callable[[_coconut_typevar_I_11], Either[T.Any, T.Any]]  #550 (line in Coconut source)
    ) -> Codec[_coconut_typevar_I_11, T.Any]:  #551 (line in Coconut source)
    """
    matchChoiceCodec :: Codec context input output -> Codec context input' output -> (newInput -> Either input input') -> Codec context newInput output
    -- choose says which codec writes something, and what it's given
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(matchChoiceCodecAs)(PossiblyJointUnion(), c1, c2, choose)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchChoiceCodec)  #547 (line in Coconut source)


_coconut_typevar_I_12 = _coconut.typing.TypeVar("_coconut_typevar_I_12", infer_variance=True)  #559 (line in Coconut source)

@_coconut_tco  #566 (line in Coconut source)
def disjointMatchChoiceCodec(  #559 (line in Coconut source)
    c1: _AnyCodec,  #560 (line in Coconut source)
    c2: _AnyCodec,  #561 (line in Coconut source)
    choose: _coconut.typing.Callable[[_coconut_typevar_I_12], Either[T.Any, T.Any]]  #562 (line in Coconut source)
    ) -> Codec[_coconut_typevar_I_12, T.Any]:  #563 (line in Coconut source)
    """
    disjointMatchChoiceCodec :: Codec context input output -> Codec context input' output -> (newInput -> Either input input') -> Codec context newInput output
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of(matchChoiceCodecAs)(DisjointUnion(), c1, c2, choose)  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointMatchChoiceCodec)  #559 (line in Coconut source)


_coconut_typevar_I_13 = _coconut.typing.TypeVar("_coconut_typevar_I_13", infer_variance=True)  #570 (line in Coconut source)

@_coconut_tco  #578 (line in Coconut source)
def matchChoiceCodecAs(  #570 (line in Coconut source)
    union_: Union,  #571 (line in Coconut source)
    c1: _AnyCodec,  #572 (line in Coconut source)
    c2: _AnyCodec,  #573 (line in Coconut source)
    choose: _coconut.typing.Callable[[_coconut_typevar_I_13], Either[T.Any, T.Any]]  #574 (line in Coconut source)
    ) -> Codec[_coconut_typevar_I_13, T.Any]:  #575 (line in Coconut source)
    """
    matchChoiceCodecAs :: Union -> Codec context input output -> Codec context input' output -> (newInput -> Either input input') -> Codec context newInput output
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), choose, EitherCodec(union_, c1, c2))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchChoiceCodecAs)  #570 (line in Coconut source)


if TYPE_CHECKING:  #582 (line in Coconut source)
    _Choices = _coconut.TypeAliasType("_Choices", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], Maybe[T.Any]], _AnyCodec])]')  # type: _coconut.typing.TypeAlias  #582 (line in Coconut source)
else:  #582 (line in Coconut source)
    _Choices = _coconut_type_alias('_Choices', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], Maybe[T.Any]], _AnyCodec])]', _coconut.globals())  #582 (line in Coconut source)



@_coconut_tco  #585 (line in Coconut source)
def matchChoicesCodec(choices: _Choices, fallback: _AnyCodec) -> _AnyCodec:  #585 (line in Coconut source)
    """
    matchChoicesCodec :: [(input -> Maybe input, Codec context input output)] -> Codec context input output -> Codec context input output
    -- writes with the first codec whose function gives a Just
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(matchChoicesCodecAs)(PossiblyJointUnion(), choices, fallback)  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchChoicesCodec)  #585 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def disjointMatchChoicesCodec(choices: _Choices, fallback: _AnyCodec) -> _AnyCodec:  #593 (line in Coconut source)
    """
    disjointMatchChoicesCodec :: [(input -> Maybe input, Codec context input output)] -> Codec context input output -> Codec context input output
    """  #596 (line in Coconut source)
    return _coconut_tail_call_of(matchChoicesCodecAs)(DisjointUnion(), choices, fallback)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointMatchChoicesCodec)  #593 (line in Coconut source)


def matchChoicesCodecAs(  #600 (line in Coconut source)
    union_: Union,  #601 (line in Coconut source)
    choices: _Choices,  #602 (line in Coconut source)
    fallback: _AnyCodec  #603 (line in Coconut source)
    ) -> _AnyCodec:  #604 (line in Coconut source)
    """
    matchChoicesCodecAs :: Union -> [(input -> Maybe input, Codec context input output)] -> Codec context input output -> Codec context input output
    """  #607 (line in Coconut source)
    return reduce(  #608 (line in Coconut source)
        lambda rest, choice: matchChoiceCodecAs(  #609 (line in Coconut source)
            union_, choice[1], rest, _coconut_partial(_chosen, choice[0])),  #610 (line in Coconut source)
        reversed(choices),  #612 (line in Coconut source)
        fallback)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchChoicesCodecAs)  #600 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def _chosen(matches: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], x: T.Any) -> Either[T.Any, T.Any]:  #617 (line in Coconut source)
    _coconut_case_match_to_1 = matches(x)  #618 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #619 (line in Coconut source)
    if TYPE_CHECKING:  #619 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #619 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #619 (line in Coconut source)
        y = _coconut.unmatched  #619 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #619 (line in Coconut source)
        _coconut_match_temp_83 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
        if _coconut_match_temp_83 is not None:  #619 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_83[0]  #619 (line in Coconut source)
            _coconut_case_match_check_1 = True  #619 (line in Coconut source)
    if _coconut_case_match_check_1:  #619 (line in Coconut source)
        y = _coconut_match_set_name_y  #619 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #619 (line in Coconut source)
        return _coconut_tail_call_of(Left)(y)  #619 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #620 (line in Coconut source)
        if TYPE_CHECKING:  #620 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #620 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #620 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #620 (line in Coconut source)
            if _coconut_match_temp_84 is not None:  #620 (line in Coconut source)
                _coconut_case_match_check_1 = True  #620 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #620 (line in Coconut source)
            return _coconut_tail_call_of(Right)(x)  #620 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #618 (line in Coconut source)
        if TYPE_CHECKING:  #618 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #618 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #618 (line in Coconut source)
                _coconut.match_already_handled()  #618 (line in Coconut source)
            else:  #618 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #618 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #618 (line in Coconut source)

    raise _coconut_MatchError('match matches (x):', _coconut_case_match_to_1)  #618 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #617 (line in Coconut source)


_coconut_typevar_I_14 = _coconut.typing.TypeVar("_coconut_typevar_I_14", infer_variance=True)  #623 (line in Coconut source)
_coconut_typevar_O_11 = _coconut.typing.TypeVar("_coconut_typevar_O_11", infer_variance=True)  #623 (line in Coconut source)

def parseAlternatives(  #623 (line in Coconut source)
    codec: Codec[_coconut_typevar_I_14, _coconut_typevar_O_11],  #624 (line in Coconut source)
    alternatives: _coconut.typing.Sequence[Codec[T.Any, _coconut_typevar_O_11]]  #625 (line in Coconut source)
    ) -> Codec[_coconut_typevar_I_14, _coconut_typevar_O_11]:  #626 (line in Coconut source)
    """
    parseAlternatives :: Codec context input output -> [Codec context input output] -> Codec context input output
    -- codec, but what it can't read, one of the alternatives may
    """  #630 (line in Coconut source)
    return reduce(  #631 (line in Coconut source)
        lambda rest, c: parseAlternative(c, rest),  #632 (line in Coconut source)
        reversed([codec, *alternatives[:-1]]),  #633 (line in Coconut source)
        alternatives[-1]  #634 (line in Coconut source)
        ) if alternatives else codec  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAlternatives)  #623 (line in Coconut source)


_coconut_typevar_I_15 = _coconut.typing.TypeVar("_coconut_typevar_I_15", infer_variance=True)  #638 (line in Coconut source)
_coconut_typevar_O_12 = _coconut.typing.TypeVar("_coconut_typevar_O_12", infer_variance=True)  #638 (line in Coconut source)

@_coconut_tco  #644 (line in Coconut source)
def parseAlternative(  #638 (line in Coconut source)
    codec: Codec[_coconut_typevar_I_15, _coconut_typevar_O_12],  #639 (line in Coconut source)
    alternative: Codec[T.Any, _coconut_typevar_O_12]  #640 (line in Coconut source)
    ) -> Codec[_coconut_typevar_I_15, _coconut_typevar_O_12]:  #641 (line in Coconut source)
    """
    parseAlternative :: Codec context input output -> Codec context input' output -> Codec context input output
    """  #644 (line in Coconut source)
    return _coconut_tail_call_of(matchChoiceCodec)(codec, alternative, Left)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAlternative)  #638 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #648 (line in Coconut source)

def enumCodec(choices: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_9, JSONCodec[_coconut_typevar_A_9]])]) -> JSONCodec[_coconut_typevar_A_9]:  #648 (line in Coconut source)
    """
    enumCodec :: Eq enum => NonEmpty (enum, Codec context enum enum) -> Codec context enum enum
    """  #651 (line in Coconut source)
    (*_coconut_where_before_0, (_coconut_where___1, _coconut_where_last_0)) = choices  #659 (line in Coconut source)


    return reduce(  #652 (line in Coconut source)
        lambda rest, choice: disjointMatchChoiceCodec(  #653 (line in Coconut source)
            choice[1], rest, _coconut_partial(_left_if, choice[0])),  #654 (line in Coconut source)
        reversed(_coconut_where_before_0), _coconut_where_last_0)  #656 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumCodec)  #648 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def _left_if(y: T.Any, x: T.Any) -> Either[T.Any, T.Any]:  #662 (line in Coconut source)
    if x == y:  #663 (line in Coconut source)
        return _coconut_tail_call_of(Left)(x)  #663 (line in Coconut source)
    return _coconut_tail_call_of(Right)(x)  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_left_if)  #662 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #666 (line in Coconut source)

@_coconut_tco  #670 (line in Coconut source)
def stringConstCodec(names: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_10, str])]) -> JSONCodec[_coconut_typevar_A_10]:  #666 (line in Coconut source)
    """
    stringConstCodec :: Eq constant => NonEmpty (constant, Text) -> JSONCodec constant
    -- values, and what each is written as
    """  #670 (line in Coconut source)
    return _coconut_tail_call_of(enumCodec)([(x, literalTextValueCodec(x, text)) for x, text in names])  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringConstCodec)  #666 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #674 (line in Coconut source)

@_coconut_tco  #677 (line in Coconut source)
def boundedEnumCodec(tp: TypeForm[_coconut_typevar_A_11], func: _coconut.typing.Callable[[_coconut_typevar_A_11], str]) -> JSONCodec[_coconut_typevar_A_11]:  #674 (line in Coconut source)
    """
    boundedEnumCodec :: (Eq enum, Enum enum, Bounded enum) => (enum -> Text) -> JSONCodec enum
    """  #677 (line in Coconut source)
    return _coconut_tail_call_of(stringConstCodec)([(x, func(x)) for x in _values(tp)])  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundedEnumCodec)  #674 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def _values(tp: T.Any) -> _coconut.typing.Iterable[T.Any]:  #681 (line in Coconut source)
    """Every value of an enumeration, which a union doesn't have to be made an Enum for."""  #682 (line in Coconut source)
    _coconut_where_variants_0 = getattr(tp, "__union_variants__", ())  #688 (line in Coconut source)


    if _coconut_where_variants_0:  #684 (line in Coconut source)
        return [variant() for variant in _coconut_where_variants_0]  #684 (line in Coconut source)
    return _coconut_tail_call_of(enumFromTo)(minBound(tp), maxBound(tp))  #686 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #681 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #691 (line in Coconut source)

@_coconut_tco  #695 (line in Coconut source)
def shownBoundedEnumCodec(tp: TypeForm[_coconut_typevar_A_12]) -> JSONCodec[_coconut_typevar_A_12]:  #691 (line in Coconut source)
    """
    shownBoundedEnumCodec :: (Show enum, Eq enum, Enum enum, Bounded enum) => JSONCodec enum
    -- the names of a union's constructors, none of which have fields
    """  #695 (line in Coconut source)
    return _coconut_tail_call_of(boundedEnumCodec)(tp, show)  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shownBoundedEnumCodec)  #691 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def mapToEncoder(x: T.Any, codec: _AnyCodec) -> Codec[T.Any, Unit]:  #699 (line in Coconut source)
    """
    mapToEncoder :: b -> Codec context b any -> Codec context a ()
    -- a codec that always writes x
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(const(()), const(x), codec)  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapToEncoder)  #699 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #707 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #707 (line in Coconut source)

@_coconut_tco  #711 (line in Coconut source)
def mapToDecoder(func: _coconut.typing.Callable[[_coconut_typevar_B_9], _coconut_typevar_A_13], codec: Codec[T.Any, _coconut_typevar_B_9]) -> Codec[T.NoReturn, _coconut_typevar_A_13]:  #707 (line in Coconut source)
    """
    mapToDecoder :: (b -> a) -> Codec context any b -> Codec context Void a
    -- a codec that's only for reading
    """  #711 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(func, ident, codec)  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapToDecoder)  #707 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #715 (line in Coconut source)

def discriminatedUnionCodec(  #715 (line in Coconut source)
    propertyName: str,  #716 (line in Coconut source)
    encoder: _coconut.typing.Callable[[_coconut_typevar_A_14], (_coconut.typing.Tuple[str, Codec[T.Any, Unit]])],  #717 (line in Coconut source)
    decoders: T.Mapping[str, (_coconut.typing.Tuple[str, Codec[T.NoReturn, _coconut_typevar_A_14]])]  #718 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_14]:  #719 (line in Coconut source)
    """
    discriminatedUnionCodec :: Text -> (input -> (Discriminator, ObjectCodec input ())) -> HashMap Discriminator (Text, ObjectCodec Void output) -> ObjectCodec input output
    -- objects with a property that says which kind they are. encoder gives its
    --  value and the codec for the rest; decoders has each kind's name for
    --  schemas, and its codec.
    """  #725 (line in Coconut source)
    return DiscriminatedUnionCodec(propertyName, encoder, decoders)  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discriminatedUnionCodec)  #715 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #729 (line in Coconut source)

@_coconut_tco  #741 (line in Coconut source)
def variantsCodec(  #729 (line in Coconut source)
    propertyName: str,  #730 (line in Coconut source)
    variants: T.Mapping[str, (_coconut.typing.Tuple[type[_coconut_typevar_A_15], JSONObjectCodec[T.Any]])]  #731 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_15]:  #732 (line in Coconut source)
    """
    A discriminatedUnionCodec for a union, from each variant's constructor and
    the codec of its fields:

        object("Shape", variantsCodec("type", {
            "circle": (Circle, record(Circle, requiredField("radius", float))),
            "square": (Square, record(Square, requiredField("side", float))),
        }))
    """  #741 (line in Coconut source)
    return _coconut_tail_call_of(discriminatedUnionCodec)(  #742 (line in Coconut source)
        propertyName,  #743 (line in Coconut source)
        _coconut_partial(_encoder_of, variants), {  #744 (line in Coconut source)
            name: (variant.__name__, T.cast(T.Any, codec))  #746 (line in Coconut source)
            for name, (variant, codec) in variants.items()})  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variantsCodec)  #729 (line in Coconut source)


def _encoder_of(  #752 (line in Coconut source)
    variants: T.Mapping[str, (_coconut.typing.Tuple[type[T.Any], _AnyCodec])],  #753 (line in Coconut source)
    x: T.Any) -> (  #754 (line in Coconut source)
    _coconut.typing.Tuple[str, Codec[T.Any, Unit]]):  #755 (line in Coconut source)
    return next(  #755 (line in Coconut source)
        ((name, mapToEncoder(x, codec))  #756 (line in Coconut source)
        for name, (variant, codec) in variants.items()  #757 (line in Coconut source)
        if (isinstance)(x, variant)))  #758 (line in Coconut source)


# Several things:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoder_of)  #752 (line in Coconut source)


_coconut_typevar_I_16 = _coconut.typing.TypeVar("_coconut_typevar_I_16", infer_variance=True)  #765 (line in Coconut source)
_coconut_typevar_O_13 = _coconut.typing.TypeVar("_coconut_typevar_O_13", infer_variance=True)  #765 (line in Coconut source)

def vectorCodec(codec: Codec[_coconut_typevar_I_16, _coconut_typevar_O_13]) -> Codec[_coconut.typing.Iterable[_coconut_typevar_I_16], T.Tuple[_coconut_typevar_O_13, ...]]:  #765 (line in Coconut source)
    """
    vectorCodec :: ValueCodec input output -> ValueCodec (Vector input) (Vector output)
    """  #768 (line in Coconut source)
    return ArrayOfCodec(None, codec)  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorCodec)  #765 (line in Coconut source)


_coconut_typevar_I_17 = _coconut.typing.TypeVar("_coconut_typevar_I_17", infer_variance=True)  #772 (line in Coconut source)
_coconut_typevar_O_14 = _coconut.typing.TypeVar("_coconut_typevar_O_14", infer_variance=True)  #772 (line in Coconut source)

@_coconut_tco  #775 (line in Coconut source)
def listCodec(codec: Codec[_coconut_typevar_I_17, _coconut_typevar_O_14]) -> Codec[_coconut.typing.Iterable[_coconut_typevar_I_17], T.List[_coconut_typevar_O_14]]:  #772 (line in Coconut source)
    """
    listCodec :: ValueCodec input output -> ValueCodec [input] [output]
    """  #775 (line in Coconut source)
    return _coconut_tail_call_of(rmapCodec)(list, vectorCodec(codec))  #776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listCodec)  #772 (line in Coconut source)


_coconut_typevar_I_18 = _coconut.typing.TypeVar("_coconut_typevar_I_18", infer_variance=True)  #779 (line in Coconut source)
_coconut_typevar_O_15 = _coconut.typing.TypeVar("_coconut_typevar_O_15", infer_variance=True)  #779 (line in Coconut source)

def nonEmptyCodec(codec: Codec[_coconut_typevar_I_18, _coconut_typevar_O_15]) -> Codec[NonEmpty[_coconut_typevar_I_18], NonEmpty[_coconut_typevar_O_15]]:  #779 (line in Coconut source)
    """
    nonEmptyCodec :: ValueCodec input output -> ValueCodec (NonEmpty input) (NonEmpty output)
    """  #782 (line in Coconut source)
    return T.cast(T.Any, bimapCodec)(_non_empty, toList, vectorCodec(codec))  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmptyCodec)  #779 (line in Coconut source)


if TYPE_CHECKING:  #786 (line in Coconut source)
    @_coconut_tco  #786 (line in Coconut source)
    def _non_empty(xs: _coconut.typing.Sequence[T.Any]) -> Either[str, NonEmpty[T.Any]]:  #786 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #788 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) >= 1:  #788 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #788 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.tuple(xs)[1:]  #788 (line in Coconut source)
            return Right(NonEmpty(x, list(_coconut_case_xs_0)))  #788 (line in Coconut source)
        return Left("Expected a nonempty list, but got an empty list.")  #789 (line in Coconut source)


else:  #786 (line in Coconut source)
    @_coconut_tco  #786 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": '_coconut.typing.Sequence[T.Any]', "return": 'Either[str, NonEmpty[T.Any]]'})  #786 (line in Coconut source)
    def _non_empty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #786 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #786 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #786 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #786 (line in Coconut source)
        if not _coconut_match_check_7:  #788 (line in Coconut source)
            if _coconut_match_args_len == 1:  #788 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #788 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_85, _coconut.list) or _coconut.isinstance(_coconut_match_temp_85, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_85, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_85) >= 1):  #788 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_85[0]  #788 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut.tuple(_coconut_match_temp_85)[1:]  #788 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_86  #788 (line in Coconut source)
                    if not _coconut_match_kwargs:  #788 (line in Coconut source)
                        _coconut_match_check_7 = True  #788 (line in Coconut source)
            if _coconut_match_check_7:  #788 (line in Coconut source)
                x = _coconut_match_set_name_x  #788 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #788 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_85, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_85, _coconut.str_like_types)):  #788 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x,) + xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #788 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, list(xs)))  #788 (line in Coconut source)

        if not _coconut_match_check_7:  #789 (line in Coconut source)
            if _coconut_match_args_len == 1:  #789 (line in Coconut source)
                if not _coconut_match_kwargs:  #789 (line in Coconut source)
                    _coconut_match_check_7 = True  #789 (line in Coconut source)
            if _coconut_match_check_7:  #789 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Expected a nonempty list, but got an empty list.")  #789 (line in Coconut source)



        if _coconut_match_check_7 is False:  #786 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _non_empty', _coconut_match_args, _coconut_match_kwargs)  #786 (line in Coconut source)




_coconut_typevar_I_19 = _coconut.typing.TypeVar("_coconut_typevar_I_19", infer_variance=True)  #792 (line in Coconut source)
_coconut_typevar_O_16 = _coconut.typing.TypeVar("_coconut_typevar_O_16", infer_variance=True)  #792 (line in Coconut source)

@_coconut_tco  #796 (line in Coconut source)
def singleOrListCodec(codec: Codec[_coconut_typevar_I_19, _coconut_typevar_O_16]) -> Codec[_coconut.typing.Sequence[_coconut_typevar_I_19], T.List[_coconut_typevar_O_16]]:  #792 (line in Coconut source)
    """
    singleOrListCodec :: ValueCodec input output -> ValueCodec [input] [output]
    -- a list of one thing is written as that thing
    """  #796 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(  #797 (line in Coconut source)
        lambda x: [x.x,] if (isinstance)(x, Left) else x.x,  #798 (line in Coconut source)
        _single_or,  #799 (line in Coconut source)
        eitherCodec(codec, listCodec(codec)))  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleOrListCodec)  #792 (line in Coconut source)


_coconut_typevar_I_20 = _coconut.typing.TypeVar("_coconut_typevar_I_20", infer_variance=True)  #804 (line in Coconut source)
_coconut_typevar_O_17 = _coconut.typing.TypeVar("_coconut_typevar_O_17", infer_variance=True)  #804 (line in Coconut source)

@_coconut_tco  #807 (line in Coconut source)
def singleOrNonEmptyCodec(codec: Codec[_coconut_typevar_I_20, _coconut_typevar_O_17]) -> Codec[NonEmpty[_coconut_typevar_I_20], NonEmpty[_coconut_typevar_O_17]]:  #804 (line in Coconut source)
    """
    singleOrNonEmptyCodec :: ValueCodec input output -> ValueCodec (NonEmpty input) (NonEmpty output)
    """  #807 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(  #808 (line in Coconut source)
        lambda x: NonEmpty(x.x, []) if (isinstance)(x, Left) else x.x,  #809 (line in Coconut source)
        _single_or,  #810 (line in Coconut source)
        eitherCodec(codec, nonEmptyCodec(codec)))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleOrNonEmptyCodec)  #804 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def _single_or(xs: T.Any) -> Either[T.Any, T.Any]:  #815 (line in Coconut source)
    _coconut_where_items_0 = tuple(toList(xs))  #817 (line in Coconut source)


    if len(_coconut_where_items_0) == 1:  #816 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_items_0[0])  #816 (line in Coconut source)
    return _coconut_tail_call_of(Right)(xs)  #816 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single_or)  #815 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #820 (line in Coconut source)

def mapCodec(  #820 (line in Coconut source)
    codec: JSONCodec[_coconut_typevar_V_0],  #821 (line in Coconut source)
    key: T.Any=str  #822 (line in Coconut source)
    ) -> JSONCodec[T.Mapping[T.Any, _coconut_typevar_V_0]]:  #823 (line in Coconut source)
    """
    mapCodec :: (Ord k, FromJSONKey k, ToJSONKey k) => JSONCodec v -> JSONCodec (Map k v)
    -- with a type for the keys
    """  #827 (line in Coconut source)
    return MapCodec(key, codec)  #828 (line in Coconut source)


#: hashMapCodec :: (Eq k, Hashable k, FromJSONKey k, ToJSONKey k) => JSONCodec v -> JSONCodec (HashMap k v)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapCodec)  #820 (line in Coconut source)


hashMapCodec = mapCodec  #832 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #835 (line in Coconut source)

@_coconut_tco  #838 (line in Coconut source)
def keyMapCodec(codec: JSONCodec[_coconut_typevar_V_1]) -> JSONCodec[T.Mapping[str, _coconut_typevar_V_1]]:  #835 (line in Coconut source)
    """
    keyMapCodec :: JSONCodec v -> JSONCodec (KeyMap v)
    """  #838 (line in Coconut source)
    return _coconut_tail_call_of(mapCodec)(codec)  #839 (line in Coconut source)


# An object's fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyMapCodec)  #835 (line in Coconut source)


_coconut_typevar_I_21 = _coconut.typing.TypeVar("_coconut_typevar_I_21", infer_variance=True)  #845 (line in Coconut source)
_coconut_typevar_O_18 = _coconut.typing.TypeVar("_coconut_typevar_O_18", infer_variance=True)  #845 (line in Coconut source)

def requiredFieldWith(  #845 (line in Coconut source)
    key: str,  #846 (line in Coconut source)
    codec: Codec[_coconut_typevar_I_21, _coconut_typevar_O_18],  #847 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #848 (line in Coconut source)
    ) -> Codec[_coconut_typevar_I_21, _coconut_typevar_O_18]:  #849 (line in Coconut source)
    """
    requiredFieldWith :: Text -> ValueCodec input output -> Text -> ObjectCodec input output
    """  #852 (line in Coconut source)
    return RequiredKeyCodec(key, codec, doc)  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requiredFieldWith)  #845 (line in Coconut source)


_coconut_typevar_I_22 = _coconut.typing.TypeVar("_coconut_typevar_I_22", infer_variance=True)  #856 (line in Coconut source)
_coconut_typevar_O_19 = _coconut.typing.TypeVar("_coconut_typevar_O_19", infer_variance=True)  #856 (line in Coconut source)

def optionalFieldWith(  #856 (line in Coconut source)
    key: str,  #857 (line in Coconut source)
    codec: Codec[_coconut_typevar_I_22, _coconut_typevar_O_19],  #858 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #859 (line in Coconut source)
    ) -> Codec[Maybe[_coconut_typevar_I_22], Maybe[_coconut_typevar_O_19]]:  #860 (line in Coconut source)
    """
    optionalFieldWith :: Text -> ValueCodec input output -> Text -> ObjectCodec (Maybe input) (Maybe output)
    -- a field that's left out for Nothing
    """  #864 (line in Coconut source)
    return OptionalKeyCodec(key, codec, doc)  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldWith)  #856 (line in Coconut source)


_coconut_typevar_I_23 = _coconut.typing.TypeVar("_coconut_typevar_I_23", infer_variance=True)  #868 (line in Coconut source)
_coconut_typevar_O_20 = _coconut.typing.TypeVar("_coconut_typevar_O_20", infer_variance=True)  #868 (line in Coconut source)

@_coconut_tco  #876 (line in Coconut source)
def optionalFieldOrNullWith(  #868 (line in Coconut source)
    key: str,  #869 (line in Coconut source)
    codec: Codec[_coconut_typevar_I_23, _coconut_typevar_O_20],  #870 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #871 (line in Coconut source)
    ) -> Codec[Maybe[_coconut_typevar_I_23], Maybe[_coconut_typevar_O_20]]:  #872 (line in Coconut source)
    """
    optionalFieldOrNullWith :: Text -> ValueCodec input output -> Text -> ObjectCodec (Maybe input) (Maybe output)
    -- the field can also be null when it's read
    """  #876 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(  #877 (line in Coconut source)
        lambda m: m.x if (isinstance)(m, Just) else nothing,  #878 (line in Coconut source)
        lambda m: Just(m) if (isinstance)(m, Just) else nothing,  #879 (line in Coconut source)
        optionalFieldWith(key, maybeCodec(codec), doc))  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldOrNullWith)  #868 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #884 (line in Coconut source)

def optionalFieldWithDefaultWith(  #884 (line in Coconut source)
    key: str,  #885 (line in Coconut source)
    codec: JSONCodec[_coconut_typevar_A_16],  #886 (line in Coconut source)
    default: _coconut_typevar_A_16,  #887 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #888 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_16]:  #889 (line in Coconut source)
    """
    optionalFieldWithDefaultWith :: Text -> JSONCodec output -> output -> Text -> ObjectCodec output output
    -- default if it isn't there, but it's always written
    """  #893 (line in Coconut source)
    return OptionalKeyWithDefaultCodec(key, codec, default, doc)  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldWithDefaultWith)  #884 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #897 (line in Coconut source)

@_coconut_tco  #906 (line in Coconut source)
def optionalFieldOrNullWithDefaultWith(  #897 (line in Coconut source)
    key: str,  #898 (line in Coconut source)
    codec: JSONCodec[_coconut_typevar_A_17],  #899 (line in Coconut source)
    default: _coconut_typevar_A_17,  #900 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #901 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_17]:  #902 (line in Coconut source)
    """
    optionalFieldOrNullWithDefaultWith :: Eq output => Text -> JSONCodec output -> output -> Text -> ObjectCodec output output
    -- null is also read as the default, which is written as null
    """  #906 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(  #907 (line in Coconut source)
        lambda m: m.x if (isinstance)(m, Just) else default,  #908 (line in Coconut source)
        lambda x: nothing if x == default else Just(x),  #909 (line in Coconut source)
        optionalFieldWithDefaultWith(key, maybeCodec(codec), Just(default), doc))  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldOrNullWithDefaultWith)  #897 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #914 (line in Coconut source)

def optionalFieldWithOmittedDefaultWith(  #914 (line in Coconut source)
    key: str,  #915 (line in Coconut source)
    codec: JSONCodec[_coconut_typevar_A_18],  #916 (line in Coconut source)
    default: _coconut_typevar_A_18,  #917 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #918 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_18]:  #919 (line in Coconut source)
    """
    optionalFieldWithOmittedDefaultWith :: Eq output => Text -> JSONCodec output -> output -> Text -> ObjectCodec output output
    -- left out if it's the default
    """  #923 (line in Coconut source)
    return OptionalKeyWithOmittedDefaultCodec(key, codec, default, doc)  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldWithOmittedDefaultWith)  #914 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #927 (line in Coconut source)

@_coconut_tco  #935 (line in Coconut source)
def optionalFieldOrNullWithOmittedDefaultWith(  #927 (line in Coconut source)
    key: str,  #928 (line in Coconut source)
    codec: JSONCodec[_coconut_typevar_A_19],  #929 (line in Coconut source)
    default: _coconut_typevar_A_19,  #930 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None  #931 (line in Coconut source)
    ) -> JSONObjectCodec[_coconut_typevar_A_19]:  #932 (line in Coconut source)
    """
    optionalFieldOrNullWithOmittedDefaultWith :: Eq output => Text -> JSONCodec output -> output -> Text -> ObjectCodec output output
    """  #935 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(  #936 (line in Coconut source)
        lambda m: m.x if (isinstance)(m, Just) else default,  #937 (line in Coconut source)
        Just,  #938 (line in Coconut source)
        optionalFieldWithOmittedDefaultWith(  #939 (line in Coconut source)
            key, maybeCodec(codec), Just(default), doc))  #940 (line in Coconut source)


# Documentation:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldOrNullWithOmittedDefaultWith)  #927 (line in Coconut source)


_coconut_typevar_I_24 = _coconut.typing.TypeVar("_coconut_typevar_I_24", infer_variance=True)  #948 (line in Coconut source)
_coconut_typevar_O_21 = _coconut.typing.TypeVar("_coconut_typevar_O_21", infer_variance=True)  #948 (line in Coconut source)

def named(name: str, codec: Codec[_coconut_typevar_I_24, _coconut_typevar_O_21]) -> Codec[_coconut_typevar_I_24, _coconut_typevar_O_21]:  #948 (line in Coconut source)
    """
    named :: Text -> ValueCodec input output -> ValueCodec input output
    -- what schemas call it, which a type that has itself inside needs
    """  #952 (line in Coconut source)
    return ReferenceCodec(name, codec)  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #948 (line in Coconut source)


_coconut_typevar_I_25 = _coconut.typing.TypeVar("_coconut_typevar_I_25", infer_variance=True)  #956 (line in Coconut source)
_coconut_typevar_O_22 = _coconut.typing.TypeVar("_coconut_typevar_O_22", infer_variance=True)  #956 (line in Coconut source)

def commented(codec: Codec[_coconut_typevar_I_25, _coconut_typevar_O_22], comment: str) -> Codec[_coconut_typevar_I_25, _coconut_typevar_O_22]:  #956 (line in Coconut source)
    """
    (<?>) :: ValueCodec input output -> Text -> ValueCodec input output
    """  #959 (line in Coconut source)
    return CommentCodec(comment, codec)  #960 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(commented)  #956 (line in Coconut source)


@_coconut_tco  #967 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(codec: T.Any, comment: str) -> _AnyCodec:  #967 (line in Coconut source)
    """
    (<?>) :: ValueCodec input output -> Text -> ValueCodec input output
    -- documentation
    """  #971 (line in Coconut source)
    return _coconut_tail_call_of(commented)(codec, comment)  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #967 (line in Coconut source)


@_coconut_tco  #975 (line in Coconut source)
def _coconut_op_U3c_U3f_U3f_U3e(codec: T.Any, comment: _coconut.typing.Sequence[str]) -> _AnyCodec:  #975 (line in Coconut source)
    """
    (<??>) :: ValueCodec input output -> [Text] -> ValueCodec input output
    -- several lines of it
    """  #979 (line in Coconut source)
    return _coconut_tail_call_of(commented)(codec, "".join([line + "\n" for line in comment]))  #980 (line in Coconut source)


# The simplest codecs:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3f_U3e)  #975 (line in Coconut source)


valueCodec: JSONCodec[Value] = ValueCodec()  #985 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #985 (line in Coconut source)
nullCodec: JSONCodec[Unit] = NullCodec()  #986 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #986 (line in Coconut source)
boolCodec: JSONCodec[bool] = BoolCodec(None)  #987 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #987 (line in Coconut source)


def textWithBoundsCodec(bounds: StringBounds) -> JSONCodec[str]:  #990 (line in Coconut source)
    """
    textWithBoundsCodec :: StringBounds -> JSONCodec Text
    """  #993 (line in Coconut source)
    return StringCodec(None, bounds)  #994 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textWithBoundsCodec)  #990 (line in Coconut source)


textCodec = textWithBoundsCodec(emptyStringBounds)  #997 (line in Coconut source)
# (Haskell's String and Text are both str)
stringCodec = textCodec  #999 (line in Coconut source)
stringWithBoundsCodec = textWithBoundsCodec  #1000 (line in Coconut source)


def scientificWithBoundsCodec(bounds: Bounds[Scientific]) -> JSONCodec[Scientific]:  #1003 (line in Coconut source)
    """
    scientificWithBoundsCodec :: Bounds Scientific -> JSONCodec Scientific
    """  #1006 (line in Coconut source)
    return NumberCodec(None, bounds)  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scientificWithBoundsCodec)  #1003 (line in Coconut source)


scientificCodec = scientificWithBoundsCodec(emptyBounds)  #1010 (line in Coconut source)
#: a float (which Haskell has no codec for, since JSON has numbers that aren't one exactly)
floatCodec: JSONCodec[float] = rmapCodec(float, T.cast(T.Any, scientificCodec))  #1012 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1012 (line in Coconut source)


def integerWithBoundsCodec(bounds: Bounds[int]) -> JSONCodec[int]:  #1015 (line in Coconut source)
    """
    integerWithBoundsCodec :: Bounds Integer -> JSONCodec Integer
    """  #1018 (line in Coconut source)
    return IntegerCodec(None, bounds)  #1019 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integerWithBoundsCodec)  #1015 (line in Coconut source)


integerCodec = integerWithBoundsCodec(emptyBounds)  #1022 (line in Coconut source)
naturalCodec: JSONCodec[Natural] = dimapCodec(  #1023 (line in Coconut source)
    Natural, int, integerWithBoundsCodec(Bounds(0)))  #1024 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1023 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1028 (line in Coconut source)

@_coconut_tco  #1032 (line in Coconut source)
def boundedIntegralCodec(tp: type[_coconut_typevar_A_20]) -> JSONCodec[_coconut_typevar_A_20]:  #1028 (line in Coconut source)
    """
    boundedIntegralCodec :: (Integral i, Bounded i) => JSONCodec i
    -- one of Data.Int's or Data.Word's types
    """  #1032 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(  #1033 (line in Coconut source)
        T.cast(T.Any, tp),  #1034 (line in Coconut source)
        T.cast(T.Any, int),  #1035 (line in Coconut source)
        integerWithBoundsCodec(boundedIntegralBounds(tp)))  #1036 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundedIntegralCodec)  #1028 (line in Coconut source)


@_coconut_tco  #1040 (line in Coconut source)
def boundedIntegralBounds(tp: T.Any) -> Bounds[int]:  #1040 (line in Coconut source)
    """
    boundedIntegralBounds :: (Integral i, Bounded i) => Bounds Integer
    """  #1043 (line in Coconut source)
    return _coconut_tail_call_of(boundedBounds(tp).__fmap__)(int)  #1044 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundedIntegralBounds)  #1040 (line in Coconut source)


@_coconut_tco  #1047 (line in Coconut source)
def _integral(n: Scientific) -> Either[str, int]:  #1047 (line in Coconut source)
    _coconut_case_match_to_2 = floatingOrInteger(n)  #1048 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #1049 (line in Coconut source)
    if TYPE_CHECKING:  #1049 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #1049 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #1049 (line in Coconut source)
        _coconut_match_temp_87 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #1049 (line in Coconut source)
        if _coconut_match_temp_87 is not None:  #1049 (line in Coconut source)
            _coconut_case_match_check_2 = True  #1049 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #1049 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"Number is not an integer: {show(n)}")  #1049 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #1050 (line in Coconut source)
        if TYPE_CHECKING:  #1050 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1050 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #1050 (line in Coconut source)
            i = _coconut.unmatched  #1050 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #1050 (line in Coconut source)
            _coconut_match_temp_88 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #1050 (line in Coconut source)
            if _coconut_match_temp_88 is not None:  #1050 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_88[0]  #1050 (line in Coconut source)
                _coconut_case_match_check_2 = True  #1050 (line in Coconut source)
        if _coconut_case_match_check_2:  #1050 (line in Coconut source)
            i = _coconut_match_set_name_i  #1050 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #1050 (line in Coconut source)
            return _coconut_tail_call_of(Right)(i)  #1050 (line in Coconut source)


    #: unsafeUnboundedIntegerCodec :: JSONCodec Integer -- reading 1e1000000000 with it takes all memory
    if _coconut_case_match_check_2 is False:  #1048 (line in Coconut source)
        if TYPE_CHECKING:  #1048 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #1048 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #1048 (line in Coconut source)
                _coconut.match_already_handled()  #1048 (line in Coconut source)
            else:  #1048 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #1048 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #1048 (line in Coconut source)

    raise _coconut_MatchError('match floatingOrInteger(n):', _coconut_case_match_to_2)  #1048 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral)  #1047 (line in Coconut source)


unsafeUnboundedIntegerCodec: JSONCodec[int] = bimapCodec(  #1054 (line in Coconut source)
    _integral, T.cast(T.Any, Scientific), scientificCodec)  #1055 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1054 (line in Coconut source)
#: unsafeUnboundedNaturalCodec :: JSONCodec Natural
unsafeUnboundedNaturalCodec: JSONCodec[Natural] = bimapCodec(  #1058 (line in Coconut source)
    lambda i: Left(f"Number is negative: {i}") if i < 0 else Right(Natural(i)),  #1059 (line in Coconut source)
    int,  #1060 (line in Coconut source)
    unsafeUnboundedIntegerCodec)  #1061 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1058 (line in Coconut source)


def literalTextCodec(text: str) -> JSONCodec[str]:  #1065 (line in Coconut source)
    """
    literalTextCodec :: Text -> JSONCodec Text
    -- only this text
    """  #1069 (line in Coconut source)
    return EqCodec(text, textCodec)  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(literalTextCodec)  #1065 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1073 (line in Coconut source)

@_coconut_tco  #1077 (line in Coconut source)
def literalTextValueCodec(x: _coconut_typevar_A_21, text: str) -> JSONCodec[_coconut_typevar_A_21]:  #1073 (line in Coconut source)
    """
    literalTextValueCodec :: value -> Text -> JSONCodec value
    -- x, which is written as text
    """  #1077 (line in Coconut source)
    return _coconut_tail_call_of(dimapCodec)(const(x), const(text), literalTextCodec(text))  #1078 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(literalTextValueCodec)  #1073 (line in Coconut source)


_coconut_typevar_I_26 = _coconut.typing.TypeVar("_coconut_typevar_I_26", infer_variance=True)  #1081 (line in Coconut source)
_coconut_typevar_O_23 = _coconut.typing.TypeVar("_coconut_typevar_O_23", infer_variance=True)  #1081 (line in Coconut source)

def object(name: str, codec: Codec[_coconut_typevar_I_26, _coconut_typevar_O_23]) -> Codec[_coconut_typevar_I_26, _coconut_typevar_O_23]:  #1081 (line in Coconut source)
    """
    object :: Text -> ObjectCodec input output -> ValueCodec input output
    """  #1084 (line in Coconut source)
    return ObjectOfCodec(name, codec)  #1085 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #1081 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1088 (line in Coconut source)

@_coconut_tco  #1093 (line in Coconut source)
def codecViaAeson(tp: TypeForm[_coconut_typevar_A_22], doc: str) -> JSONCodec[_coconut_typevar_A_22]:  #1088 (line in Coconut source)
    """
    codecViaAeson :: (FromJSON a, ToJSON a) => Text -> JSONCodec a
    -- however Data.Aeson reads and writes it, about which the schema can only
    --  say doc
    """  #1093 (line in Coconut source)
    return _coconut_tail_call_of(commented)(  #1094 (line in Coconut source)
        bimapCodec(lambda value: parseJSON(tp, value), T.cast(T.Any, toJSON), valueCodec), doc)  #1095 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codecViaAeson)  #1088 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1099 (line in Coconut source)

@_coconut_tco  #1103 (line in Coconut source)
def unsafeCodecViaAesonString(tp: TypeForm[_coconut_typevar_A_23], doc: str) -> JSONCodec[_coconut_typevar_A_23]:  #1099 (line in Coconut source)
    """
    unsafeCodecViaAesonString :: (FromJSON a, ToJSON a) => Text -> JSONCodec a
    -- for a type that Data.Aeson writes as a String
    """  #1103 (line in Coconut source)
    return _coconut_tail_call_of(commented)(  #1104 (line in Coconut source)
        bimapCodec(  #1105 (line in Coconut source)
            lambda text: parseJSON(tp, String(text)),  #1106 (line in Coconut source)
            lambda x: T.cast(String, toJSON(x)).text,  #1107 (line in Coconut source)
            textCodec),  #1108 (line in Coconut source)
        doc)  #1110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeCodecViaAesonString)  #1099 (line in Coconut source)


__all__ = [  #1114 (line in Coconut source)
    "apCodec",  #1115 (line in Coconut source)
    "ApCodec",  #1116 (line in Coconut source)
    "ArrayOfCodec",  #1117 (line in Coconut source)
    "BimapCodec",  #1118 (line in Coconut source)
    "bimapCodec",  #1119 (line in Coconut source)
    "BitSInt",  #1120 (line in Coconut source)
    "BitUInt",  #1121 (line in Coconut source)
    "BoolCodec",  #1122 (line in Coconut source)
    "boolCodec",  #1123 (line in Coconut source)
    "boundedBounds",  #1124 (line in Coconut source)
    "boundedEnumCodec",  #1125 (line in Coconut source)
    "boundedIntegralBounds",  #1126 (line in Coconut source)
    "boundedIntegralCodec",  #1127 (line in Coconut source)
    "Bounds",  #1128 (line in Coconut source)
    "checkBounds",  #1129 (line in Coconut source)
    "checkStringBounds",  #1130 (line in Coconut source)
    "Codec",  #1131 (line in Coconut source)
    "CodecOf",  #1132 (line in Coconut source)
    "codecViaAeson",  #1133 (line in Coconut source)
    "CommentCodec",  #1134 (line in Coconut source)
    "commented",  #1135 (line in Coconut source)
    "dimapCodec",  #1136 (line in Coconut source)
    "DiscriminatedUnionCodec",  #1137 (line in Coconut source)
    "discriminatedUnionCodec",  #1138 (line in Coconut source)
    "disjointEitherCodec",  #1139 (line in Coconut source)
    "disjointMatchChoiceCodec",  #1140 (line in Coconut source)
    "disjointMatchChoicesCodec",  #1141 (line in Coconut source)
    "DisjointUnion",  #1142 (line in Coconut source)
    "EitherCodec",  #1143 (line in Coconut source)
    "eitherCodec",  #1144 (line in Coconut source)
    "emptyBounds",  #1145 (line in Coconut source)
    "emptyStringBounds",  #1146 (line in Coconut source)
    "enumCodec",  #1147 (line in Coconut source)
    "EqCodec",  #1148 (line in Coconut source)
    "fields",  #1149 (line in Coconut source)
    "floatCodec",  #1150 (line in Coconut source)
    "found",  #1151 (line in Coconut source)
    "guessIntegerBoundsSymbolic",  #1152 (line in Coconut source)
    "guessIntegerSymbolic",  #1153 (line in Coconut source)
    "hashMapCodec",  #1154 (line in Coconut source)
    "IntegerBoundsSymbolic",  #1155 (line in Coconut source)
    "integerCodec",  #1156 (line in Coconut source)
    "IntegerCodec",  #1157 (line in Coconut source)
    "IntegerSymbolic",  #1158 (line in Coconut source)
    "integerWithBoundsCodec",  #1159 (line in Coconut source)
    "JSONCodec",  #1160 (line in Coconut source)
    "JSONObjectCodec",  #1161 (line in Coconut source)
    "keyMapCodec",  #1162 (line in Coconut source)
    "listCodec",  #1163 (line in Coconut source)
    "literalTextCodec",  #1164 (line in Coconut source)
    "literalTextValueCodec",  #1165 (line in Coconut source)
    "lmapCodec",  #1166 (line in Coconut source)
    "mapCodec",  #1167 (line in Coconut source)
    "MapCodec",  #1168 (line in Coconut source)
    "mapToDecoder",  #1169 (line in Coconut source)
    "mapToEncoder",  #1170 (line in Coconut source)
    "matchChoiceCodec",  #1171 (line in Coconut source)
    "matchChoiceCodecAs",  #1172 (line in Coconut source)
    "matchChoicesCodec",  #1173 (line in Coconut source)
    "matchChoicesCodecAs",  #1174 (line in Coconut source)
    "maybeCodec",  #1175 (line in Coconut source)
    "MinusPowerOf2",  #1176 (line in Coconut source)
    "MinusPowerOf2MinusOne",  #1177 (line in Coconut source)
    "named",  #1178 (line in Coconut source)
    "naturalCodec",  #1179 (line in Coconut source)
    "nonEmptyCodec",  #1180 (line in Coconut source)
    "nullCodec",  #1181 (line in Coconut source)
    "NullCodec",  #1182 (line in Coconut source)
    "NumberCodec",  #1183 (line in Coconut source)
    "object",  #1184 (line in Coconut source)
    "ObjectOfCodec",  #1185 (line in Coconut source)
    "optionalCodec",  #1186 (line in Coconut source)
    "optionalFieldOrNullWith",  #1187 (line in Coconut source)
    "optionalFieldOrNullWithDefaultWith",  #1188 (line in Coconut source)
    "optionalFieldOrNullWithOmittedDefaultWith",  #1189 (line in Coconut source)
    "optionalFieldWith",  #1190 (line in Coconut source)
    "optionalFieldWithDefaultWith",  #1191 (line in Coconut source)
    "optionalFieldWithOmittedDefaultWith",  #1192 (line in Coconut source)
    "OptionalKeyCodec",  #1193 (line in Coconut source)
    "OptionalKeyWithDefaultCodec",  #1194 (line in Coconut source)
    "OptionalKeyWithOmittedDefaultCodec",  #1195 (line in Coconut source)
    "OtherInteger",  #1196 (line in Coconut source)
    "OtherIntegerBounds",  #1197 (line in Coconut source)
    "parseAlternative",  #1198 (line in Coconut source)
    "parseAlternatives",  #1199 (line in Coconut source)
    "possiblyJointEitherCodec",  #1200 (line in Coconut source)
    "PossiblyJointUnion",  #1201 (line in Coconut source)
    "PowerOf2",  #1202 (line in Coconut source)
    "PowerOf2MinusOne",  #1203 (line in Coconut source)
    "PureCodec",  #1204 (line in Coconut source)
    "pureCodec",  #1205 (line in Coconut source)
    "record",  #1206 (line in Coconut source)
    "ReferenceCodec",  #1207 (line in Coconut source)
    "requiredFieldWith",  #1208 (line in Coconut source)
    "RequiredKeyCodec",  #1209 (line in Coconut source)
    "rmapCodec",  #1210 (line in Coconut source)
    "scientificCodec",  #1211 (line in Coconut source)
    "scientificWithBoundsCodec",  #1212 (line in Coconut source)
    "showCodecABit",  #1213 (line in Coconut source)
    "shownBoundedEnumCodec",  #1214 (line in Coconut source)
    "singleOrListCodec",  #1215 (line in Coconut source)
    "singleOrNonEmptyCodec",  #1216 (line in Coconut source)
    "StringBounds",  #1217 (line in Coconut source)
    "StringCodec",  #1218 (line in Coconut source)
    "stringCodec",  #1219 (line in Coconut source)
    "stringConstCodec",  #1220 (line in Coconut source)
    "stringWithBoundsCodec",  #1221 (line in Coconut source)
    "textCodec",  #1222 (line in Coconut source)
    "textWithBoundsCodec",  #1223 (line in Coconut source)
    "Union",  #1224 (line in Coconut source)
    "unsafeCodecViaAesonString",  #1225 (line in Coconut source)
    "unsafeUnboundedIntegerCodec",  #1226 (line in Coconut source)
    "unsafeUnboundedNaturalCodec",  #1227 (line in Coconut source)
    "valueCodec",  #1228 (line in Coconut source)
    "ValueCodec",  #1229 (line in Coconut source)
    "variantsCodec",  #1230 (line in Coconut source)
    "vectorCodec",  #1231 (line in Coconut source)
    "Zero", "_coconut_op_U3d_U2e", "_coconut_op_U3c_U3f_U3e", "_coconut_op_U3c_U3f_U3f_U3e"]  #1232 (line in Coconut source)
