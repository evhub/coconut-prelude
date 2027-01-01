#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8623e421

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/ExtendedReal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ExtendedReal (the extended-reals package): numbers of any type, or
whatever else has an order, with an infinity at each end.

    Finite(3) < inf
    inf - 5 == inf
    [x for x in (NegInf(), Finite(Rational(1, 3))) if isFinite(x)]

A plain number beside one of these is turned into one, with a float's infinities
as these, so 3 < inf and Finite(3) == 3 too. What has no answer, such as
inf - inf, raises an ArithmeticError.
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



import math as _math  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.deriving import deriving  #17 (line in Coconut source)
from prelude.base.deriving import Foldable  #17 (line in Coconut source)
from prelude.base.deriving import Read  #17 (line in Coconut source)
from prelude.base.deriving import Traversable  #17 (line in Coconut source)
from prelude.base.num import FloatingNumber  #18 (line in Coconut source)
from prelude.base.num import signum  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Extended: 'Extended[_coconut.typing.Any]'  #22 (line in Coconut source)
@deriving(Read, Foldable, Traversable)  #21 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Extended'))  #22 (line in Coconut source)
class _coconut_union_Extended(_coconut.union_base, FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data Extended r = NegInf | Finite r | PosInf
    """  #25 (line in Coconut source)

    # (_order is what they're compared by, which Python does by itself)

    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Extended[_coconut.typing.Any]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Extended[_coconut.typing.Any]]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('NegInf', 'Finite', 'PosInf')  #22 (line in Coconut source)

    if TYPE_CHECKING:  #39 (line in Coconut source)
        def __eq__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            _coconut_case_instance_0 = _coconut.instance_of(_kinds, _coconut.typing.cast(_kinds, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #41 (line in Coconut source)
            if _coconut.is_instance(other, _coconut_case_instance_0):  #41 (line in Coconut source)
                _coconut_case_other_0 = other  #41 (line in Coconut source)
                return self._order() == _coconut_case_other_0._order()  #41 (line in Coconut source)
            # (a nan isn't equal to itself, nor to anything else)
            return other == other and self == extended(other)  #43 (line in Coconut source)

    else:  #39 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'T.Any', "return": 'bool'}, classdict=_coconut.locals())  #39 (line in Coconut source)
        def __eq__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #41 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #41 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #41 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, _kinds):  #41 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    self = _coconut_match_set_name_self  #41 (line in Coconut source)
                    other = _coconut_match_set_name_other  #41 (line in Coconut source)

                    return self._order() == other._order()  #41 (line in Coconut source)


            if not _coconut_match_check_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #43 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #43 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #43 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_3  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    self = _coconut_match_set_name_self  #43 (line in Coconut source)
                    other = _coconut_match_set_name_other  #43 (line in Coconut source)

                    return other == other and self == extended(other)  #43 (line in Coconut source)


            if _coconut_match_check_0 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __eq__', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




    def __lt__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        return self._order() < extended(other)._order()  #45 (line in Coconut source)


    def __le__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)
        return (self._order() <= extended(other)._order())  #48 (line in Coconut source)


    def __gt__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
        return self._order() > extended(other)._order()  #51 (line in Coconut source)


    def __ge__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return (self._order() >= extended(other)._order())  #54 (line in Coconut source)


    if TYPE_CHECKING:  #57 (line in Coconut source)
        def __hash__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)

            if _coconut.isinstance(self, Finite):  #59 (line in Coconut source)
                x = self.x  #59 (line in Coconut source)
                return hash(x)  #59 (line in Coconut source)
            return hash(toRealFloat(self))  #60 (line in Coconut source)

    else:  #57 (line in Coconut source)
        @_coconut_match_params('0 self', {"return": 'int'}, classdict=_coconut.locals())  #57 (line in Coconut source)
        def __hash__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #57 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
            if not _coconut_match_check_1:  #59 (line in Coconut source)
                if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Finite):  #59 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Finite, 'Finite', 1)  #59 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_1 = True  #59 (line in Coconut source)
                if _coconut_match_check_1:  #59 (line in Coconut source)
                    x = _coconut_match_set_name_x  #59 (line in Coconut source)

                    return hash(x)  #59 (line in Coconut source)

            if not _coconut_match_check_1:  #60 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #60 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_1 = True  #60 (line in Coconut source)
                if _coconut_match_check_1:  #60 (line in Coconut source)
                    self = _coconut_match_set_name_self  #60 (line in Coconut source)

                    return hash(toRealFloat(self))  #60 (line in Coconut source)


            if _coconut_match_check_1 is False:  #57 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __hash__', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




    if TYPE_CHECKING:  #62 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Extended[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #62 (line in Coconut source)
                if _coconut.isinstance(self, NegInf) or _coconut.isinstance(self, Finite) or _coconut.isinstance(self, PosInf):  #62 (line in Coconut source)
                    pass  #62 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #62 (line in Coconut source)
            if _coconut.isinstance(self, NegInf):  #64 (line in Coconut source)
                return NegInf()  #64 (line in Coconut source)
            if _coconut.isinstance(self, Finite):  #65 (line in Coconut source)
                x = self.x  #65 (line in Coconut source)
                return Finite(func(x))  #65 (line in Coconut source)
            if _coconut.isinstance(self, PosInf):  #66 (line in Coconut source)
                return PosInf()  #66 (line in Coconut source)

            raise _coconut.NotImplementedError  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #62 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #62 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #62 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #62 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
            if not _coconut_match_check_2:  #64 (line in Coconut source)
                if _coconut_match_args_len == 2:  #64 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, NegInf):  #64 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, NegInf, 'NegInf', 0)  #64 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_2 = True  #64 (line in Coconut source)
                if _coconut_match_check_2:  #64 (line in Coconut source)

                    return NegInf()  #64 (line in Coconut source)

            if not _coconut_match_check_2:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #65 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Finite):  #65 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, Finite, 'Finite', 1)  #65 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10  #65 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_2 = True  #65 (line in Coconut source)
                if _coconut_match_check_2:  #65 (line in Coconut source)
                    x = _coconut_match_set_name_x  #65 (line in Coconut source)
                    func = _coconut_match_set_name_func  #65 (line in Coconut source)

                    return Finite(func(x))  #65 (line in Coconut source)

            if not _coconut_match_check_2:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
                if _coconut_match_args_len == 2:  #66 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, PosInf):  #66 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, PosInf, 'PosInf', 0)  #66 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_2 = True  #66 (line in Coconut source)
                if _coconut_match_check_2:  #66 (line in Coconut source)

                    return PosInf()  #66 (line in Coconut source)


            if _coconut_match_check_2 is False:  #62 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




    if TYPE_CHECKING:  #68 (line in Coconut source)
        def __float__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]]) -> float:  # pyright: ignore[reportGeneralTypeIssues]  #68 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #68 (line in Coconut source)
                if _coconut.isinstance(self, NegInf) or _coconut.isinstance(self, Finite) or _coconut.isinstance(self, PosInf):  #68 (line in Coconut source)
                    pass  #68 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #68 (line in Coconut source)
            if _coconut.isinstance(self, NegInf):  #70 (line in Coconut source)
                return -_math.inf  #70 (line in Coconut source)
            if _coconut.isinstance(self, Finite):  # type: ignore  #71 (line in Coconut source)
                x = self.x  # type: ignore  #71 (line in Coconut source)
                return float(x)  # type: ignore  #71 (line in Coconut source)
            if _coconut.isinstance(self, PosInf):  #72 (line in Coconut source)
                return _math.inf  #72 (line in Coconut source)

            raise _coconut.NotImplementedError  #68 (line in Coconut source)
    else:  #68 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'float'}, classdict=_coconut.locals())  #68 (line in Coconut source)
        def __float__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #68 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #68 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #68 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
            if not _coconut_match_check_3:  #70 (line in Coconut source)
                if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, NegInf):  #70 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, NegInf, 'NegInf', 0)  #70 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_3 = True  #70 (line in Coconut source)
                if _coconut_match_check_3:  #70 (line in Coconut source)

                    return -_math.inf  #70 (line in Coconut source)

            if not _coconut_match_check_3:  # type: ignore  #71 (line in Coconut source)
                if _coconut_match_args_len == 1:  # type: ignore  #71 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  # type: ignore  #71 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Finite):  # type: ignore  #71 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Finite, 'Finite', 1)  # type: ignore  #71 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  # type: ignore  #71 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  # type: ignore  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #71 (line in Coconut source)
                                _coconut_match_check_3 = True  # type: ignore  #71 (line in Coconut source)
                if _coconut_match_check_3:  # type: ignore  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #71 (line in Coconut source)

                    return float(x)  # type: ignore  #71 (line in Coconut source)

            if not _coconut_match_check_3:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, PosInf):  #72 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, PosInf, 'PosInf', 0)  #72 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_3 = True  #72 (line in Coconut source)
                if _coconut_match_check_3:  #72 (line in Coconut source)

                    return _math.inf  #72 (line in Coconut source)


            if _coconut_match_check_3 is False:  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __float__', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




    if TYPE_CHECKING:  #74 (line in Coconut source)
        @_coconut_tco  #74 (line in Coconut source)
        def __add__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> Extended[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)

            if _coconut.isinstance(self, Finite):  #76 (line in Coconut source)
                _coconut_case_x_0 = self.x  #76 (line in Coconut source)
                _coconut_case_other_1 = other  #76 (line in Coconut source)
                if not (isinstance)(_coconut_case_other_1, _kinds):  #76 (line in Coconut source)
                    return extended(_coconut_case_x_0 + _coconut_case_other_1)  #76 (line in Coconut source)
            _coconut_case_self_0 = _coconut_sentinel  #77 (line in Coconut source)
            _coconut_case_other_2 = other  #77 (line in Coconut source)
            if not (isinstance)(_coconut_case_other_2, _kinds):  #77 (line in Coconut source)
                return _coconut_case_self_0 + extended(_coconut_case_other_2)  #77 (line in Coconut source)
            _coconut_case_item_0 = other  #78 (line in Coconut source)
            if _coconut.isinstance(self, Finite) and _coconut.bool():  #78 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Finite)  #78 (line in Coconut source)
                _coconut_case_x_1 = self.x  #78 (line in Coconut source)
                y = _coconut_case_item_0.x  #78 (line in Coconut source)
                return Finite(_coconut_case_x_1 + y)  #78 (line in Coconut source)
            _coconut_case_item_1 = other  #79 (line in Coconut source)
            if _coconut.isinstance(self, PosInf) and _coconut.bool():  #79 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, NegInf)  #79 (line in Coconut source)
                raise ArithmeticError("PosInf + NegInf is undefined")  #80 (line in Coconut source)
            _coconut_case_item_2 = other  #81 (line in Coconut source)
            if _coconut.isinstance(self, NegInf) and _coconut.bool():  #81 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, PosInf)  #81 (line in Coconut source)
                raise ArithmeticError("NegInf + PosInf is undefined")  #82 (line in Coconut source)
            if _coconut.isinstance(self, Finite):  #83 (line in Coconut source)
                _coconut_case_other_3 = _coconut_sentinel  #83 (line in Coconut source)
                return _coconut_case_other_3  #83 (line in Coconut source)
            _coconut_case_self_1 = _coconut_sentinel  #84 (line in Coconut source)
            return _coconut_case_self_1  #84 (line in Coconut source)

    else:  #74 (line in Coconut source)
        @_coconut_tco  #74 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'T.Any', "return": 'Extended[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #74 (line in Coconut source)
        def __add__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
            if not _coconut_match_check_4:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Finite):  #76 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, Finite, 'Finite', 1)  #76 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_21  #76 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_4 = True  #76 (line in Coconut source)
                if _coconut_match_check_4:  #76 (line in Coconut source)
                    x = _coconut_match_set_name_x  #76 (line in Coconut source)
                    other = _coconut_match_set_name_other  #76 (line in Coconut source)
                    if not (isinstance)(other, _kinds):  #76 (line in Coconut source)

                        return _coconut_tail_call_of(extended)(x + other)  #76 (line in Coconut source)
                    else:  #76 (line in Coconut source)
                        _coconut_match_check_4 = False  #76 (line in Coconut source)

            if not _coconut_match_check_4:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #77 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #77 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_23  #77 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_24  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_4 = True  #77 (line in Coconut source)
                if _coconut_match_check_4:  #77 (line in Coconut source)
                    self = _coconut_match_set_name_self  #77 (line in Coconut source)
                    other = _coconut_match_set_name_other  #77 (line in Coconut source)
                    if not (isinstance)(other, _kinds):  #77 (line in Coconut source)

                        return self + extended(other)  #77 (line in Coconut source)
                    else:  #77 (line in Coconut source)
                        _coconut_match_check_4 = False  #77 (line in Coconut source)

            if not _coconut_match_check_4:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #78 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_25, Finite)) and (_coconut.isinstance(_coconut_match_temp_26, Finite)):  #78 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_25, Finite, 'Finite', 1)  #78 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_26, Finite, 'Finite', 1)  #78 (line in Coconut source)
                        if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_28 is not None):  #78 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_27[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_28[0]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_4 = True  #78 (line in Coconut source)
                if _coconut_match_check_4:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)
                    y = _coconut_match_set_name_y  #78 (line in Coconut source)

                    return Finite(x + y)  #78 (line in Coconut source)

            if not _coconut_match_check_4:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #79 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_29, PosInf)) and (_coconut.isinstance(_coconut_match_temp_30, NegInf)):  #79 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_29, PosInf, 'PosInf', 0)  #79 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_30, NegInf, 'NegInf', 0)  #79 (line in Coconut source)
                        if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_4 = True  #79 (line in Coconut source)
                if _coconut_match_check_4:  #79 (line in Coconut source)

                    raise ArithmeticError("PosInf + NegInf is undefined")  #80 (line in Coconut source)

            if not _coconut_match_check_4:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 2:  #81 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #81 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_33, NegInf)) and (_coconut.isinstance(_coconut_match_temp_34, PosInf)):  #81 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, NegInf, 'NegInf', 0)  #81 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_34, PosInf, 'PosInf', 0)  #81 (line in Coconut source)
                        if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_4 = True  #81 (line in Coconut source)
                if _coconut_match_check_4:  #81 (line in Coconut source)

                    raise ArithmeticError("NegInf + PosInf is undefined")  #82 (line in Coconut source)

            if not _coconut_match_check_4:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #83 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, Finite):  #83 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_37, Finite, 'Finite', 1)  #83 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_38  #83 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_4 = True  #83 (line in Coconut source)
                if _coconut_match_check_4:  #83 (line in Coconut source)
                    other = _coconut_match_set_name_other  #83 (line in Coconut source)

                    return other  #83 (line in Coconut source)

            if not _coconut_match_check_4:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_4 = True  #84 (line in Coconut source)
                if _coconut_match_check_4:  #84 (line in Coconut source)
                    self = _coconut_match_set_name_self  #84 (line in Coconut source)

                    return self  #84 (line in Coconut source)


            if _coconut_match_check_4 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __add__', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




    def __radd__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> Extended[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
        return extended(other) + self  #86 (line in Coconut source)


    if TYPE_CHECKING:  #88 (line in Coconut source)
        def __neg__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]]) -> Extended[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #88 (line in Coconut source)
                if _coconut.isinstance(self, NegInf) or _coconut.isinstance(self, Finite) or _coconut.isinstance(self, PosInf):  #88 (line in Coconut source)
                    pass  #88 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #88 (line in Coconut source)
            if _coconut.isinstance(self, NegInf):  #90 (line in Coconut source)
                return PosInf()  #90 (line in Coconut source)
            if _coconut.isinstance(self, Finite):  # type: ignore  #91 (line in Coconut source)
                x = self.x  # type: ignore  #91 (line in Coconut source)
                return Finite(-x)  # type: ignore  #91 (line in Coconut source)
            if _coconut.isinstance(self, PosInf):  #92 (line in Coconut source)
                return NegInf()  #92 (line in Coconut source)

            # (not self + -other, so that it's also right for dates)
            raise _coconut.NotImplementedError  #88 (line in Coconut source)
    else:  #88 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Extended[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #88 (line in Coconut source)
        def __neg__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #88 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #88 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #88 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
            if not _coconut_match_check_5:  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, NegInf):  #90 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, NegInf, 'NegInf', 0)  #90 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_5 = True  #90 (line in Coconut source)
                if _coconut_match_check_5:  #90 (line in Coconut source)

                    return PosInf()  #90 (line in Coconut source)

            if not _coconut_match_check_5:  # type: ignore  #91 (line in Coconut source)
                if _coconut_match_args_len == 1:  # type: ignore  #91 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  # type: ignore  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Finite):  # type: ignore  #91 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, Finite, 'Finite', 1)  # type: ignore  #91 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  # type: ignore  #91 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_43[0]  # type: ignore  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #91 (line in Coconut source)
                                _coconut_match_check_5 = True  # type: ignore  #91 (line in Coconut source)
                if _coconut_match_check_5:  # type: ignore  #91 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #91 (line in Coconut source)

                    return Finite(-x)  # type: ignore  #91 (line in Coconut source)

            if not _coconut_match_check_5:  #92 (line in Coconut source)
                if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, PosInf):  #92 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_match_temp_44, PosInf, 'PosInf', 0)  #92 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_5 = True  #92 (line in Coconut source)
                if _coconut_match_check_5:  #92 (line in Coconut source)

                    return NegInf()  #92 (line in Coconut source)



            if _coconut_match_check_5 is False:  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __neg__', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




    if TYPE_CHECKING:  #95 (line in Coconut source)
        def __sub__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> Extended[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)

            _coconut_case_other_4 = other  #97 (line in Coconut source)
            if not (isinstance)(_coconut_case_other_4, _kinds):  #97 (line in Coconut source)
                return self - extended(_coconut_case_other_4)  #97 (line in Coconut source)
            _coconut_case_item_3 = other  #98 (line in Coconut source)
            if _coconut.isinstance(self, Finite) and _coconut.bool():  #98 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, Finite)  #98 (line in Coconut source)
                x = self.x  #98 (line in Coconut source)
                y = _coconut_case_item_3.x  #98 (line in Coconut source)
                return Finite(x - y)  #98 (line in Coconut source)
            _coconut_case_self_2 = _coconut_sentinel  #99 (line in Coconut source)
            return _coconut_case_self_2 + -other  #99 (line in Coconut source)

    else:  #95 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'T.Any', "return": 'Extended[T.Any]'}, classdict=_coconut.locals())  #95 (line in Coconut source)
        def __sub__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #95 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #95 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #95 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #95 (line in Coconut source)
            if not _coconut_match_check_6:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #97 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #97 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_46  #97 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_47  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_6 = True  #97 (line in Coconut source)
                if _coconut_match_check_6:  #97 (line in Coconut source)
                    self = _coconut_match_set_name_self  #97 (line in Coconut source)
                    other = _coconut_match_set_name_other  #97 (line in Coconut source)
                    if not (isinstance)(other, _kinds):  #97 (line in Coconut source)

                        return self - extended(other)  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        _coconut_match_check_6 = False  #97 (line in Coconut source)

            if not _coconut_match_check_6:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
                if _coconut_match_args_len == 2:  #98 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #98 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1]  #98 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_48, Finite)) and (_coconut.isinstance(_coconut_match_temp_49, Finite)):  #98 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_48, Finite, 'Finite', 1)  #98 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_data_fields(_coconut_match_temp_49, Finite, 'Finite', 1)  #98 (line in Coconut source)
                        if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_51 is not None):  #98 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_50[0]  #98 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_51[0]  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_6 = True  #98 (line in Coconut source)
                if _coconut_match_check_6:  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
                    y = _coconut_match_set_name_y  #98 (line in Coconut source)

                    return Finite(x - y)  #98 (line in Coconut source)

            if not _coconut_match_check_6:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #99 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #99 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_52  #99 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_53  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_6 = True  #99 (line in Coconut source)
                if _coconut_match_check_6:  #99 (line in Coconut source)
                    self = _coconut_match_set_name_self  #99 (line in Coconut source)
                    other = _coconut_match_set_name_other  #99 (line in Coconut source)

                    return self + -other  #99 (line in Coconut source)


            if _coconut_match_check_6 is False:  #95 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __sub__', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




    def __rsub__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> Extended[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #101 (line in Coconut source)
        return extended(other) - self  #101 (line in Coconut source)


    if TYPE_CHECKING:  #103 (line in Coconut source)
        def __mul__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> Extended[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)

            _coconut_case_other_5 = other  #105 (line in Coconut source)
            if not (isinstance)(_coconut_case_other_5, _kinds):  #105 (line in Coconut source)
                return self * extended(_coconut_case_other_5)  #105 (line in Coconut source)
            _coconut_case_item_4 = other  #106 (line in Coconut source)
            if _coconut.isinstance(self, Finite) and _coconut.bool():  #106 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, Finite)  #106 (line in Coconut source)
                _coconut_case_x_2 = self.x  #106 (line in Coconut source)
                y = _coconut_case_item_4.x  #106 (line in Coconut source)
                return Finite(_coconut_case_x_2 * y)  #106 (line in Coconut source)
            # (as in Haskell, 0 times anything is 0)
            if _coconut.isinstance(self, Finite):  # type: ignore  #108 (line in Coconut source)
                _coconut_case_other_6 = _coconut_sentinel  # type: ignore  #108 (line in Coconut source)
                _coconut_case_x_3 = self.x  # type: ignore  #108 (line in Coconut source)
                return Finite(_coconut_case_x_3) if _coconut_case_x_3 == 0 else _coconut_case_other_6 if _coconut_case_x_3 > 0 else -_coconut_case_other_6  # type: ignore  #108 (line in Coconut source)
            if _coconut.isinstance(other, Finite):  #109 (line in Coconut source)
                _coconut_case_other_7 = other  #109 (line in Coconut source)
                return _coconut_case_other_7 * self  #109 (line in Coconut source)
            _coconut_case_other_8 = _coconut_sentinel  #110 (line in Coconut source)
            return PosInf() if self == _coconut_case_other_8 else NegInf()  #110 (line in Coconut source)

    else:  #103 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'T.Any', "return": 'Extended[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #103 (line in Coconut source)
        def __mul__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #103 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
            if not _coconut_match_check_7:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #105 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #105 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_54  #105 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_55  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_7 = True  #105 (line in Coconut source)
                if _coconut_match_check_7:  #105 (line in Coconut source)
                    self = _coconut_match_set_name_self  #105 (line in Coconut source)
                    other = _coconut_match_set_name_other  #105 (line in Coconut source)
                    if not (isinstance)(other, _kinds):  #105 (line in Coconut source)

                        return self * extended(other)  #105 (line in Coconut source)
                    else:  #105 (line in Coconut source)
                        _coconut_match_check_7 = False  #105 (line in Coconut source)

            if not _coconut_match_check_7:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                if _coconut_match_args_len == 2:  #106 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #106 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1]  #106 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_56, Finite)) and (_coconut.isinstance(_coconut_match_temp_57, Finite)):  #106 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_56, Finite, 'Finite', 1)  #106 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_57, Finite, 'Finite', 1)  #106 (line in Coconut source)
                        if (_coconut_match_temp_58 is not None) and (_coconut_match_temp_59 is not None):  #106 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_58[0]  #106 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_59[0]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_7 = True  #106 (line in Coconut source)
                if _coconut_match_check_7:  #106 (line in Coconut source)
                    x = _coconut_match_set_name_x  #106 (line in Coconut source)
                    y = _coconut_match_set_name_y  #106 (line in Coconut source)

                    return Finite(x * y)  #106 (line in Coconut source)


            if not _coconut_match_check_7:  # type: ignore  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #108 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  # type: ignore  #108 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  # type: ignore  #108 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  # type: ignore  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Finite):  # type: ignore  #108 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_data_fields(_coconut_match_temp_60, Finite, 'Finite', 1)  # type: ignore  #108 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_61  # type: ignore  #108 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  # type: ignore  #108 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_62[0]  # type: ignore  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #108 (line in Coconut source)
                                _coconut_match_check_7 = True  # type: ignore  #108 (line in Coconut source)
                if _coconut_match_check_7:  # type: ignore  #108 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #108 (line in Coconut source)
                    other = _coconut_match_set_name_other  # type: ignore  #108 (line in Coconut source)

                    return Finite(x) if x == 0 else other if x > 0 else -other  # type: ignore  #108 (line in Coconut source)

            if not _coconut_match_check_7:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #109 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Finite):  #109 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_63  #109 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_64  #109 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_64, Finite, 'Finite', 1)  #109 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_7 = True  #109 (line in Coconut source)
                if _coconut_match_check_7:  #109 (line in Coconut source)
                    self = _coconut_match_set_name_self  #109 (line in Coconut source)
                    other = _coconut_match_set_name_other  #109 (line in Coconut source)

                    return other * self  #109 (line in Coconut source)

            if not _coconut_match_check_7:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #110 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #110 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_66  #110 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_67  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_7 = True  #110 (line in Coconut source)
                if _coconut_match_check_7:  #110 (line in Coconut source)
                    self = _coconut_match_set_name_self  #110 (line in Coconut source)
                    other = _coconut_match_set_name_other  #110 (line in Coconut source)

                    return PosInf() if self == other else NegInf()  #110 (line in Coconut source)


            if _coconut_match_check_7 is False:  #103 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mul__', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




    def __rmul__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> Extended[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)
        return extended(other) * self  #112 (line in Coconut source)


    if TYPE_CHECKING:  #114 (line in Coconut source)
        def __truediv__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> Extended[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)

            _coconut_case_other_9 = other  #116 (line in Coconut source)
            if not (isinstance)(_coconut_case_other_9, _kinds):  #116 (line in Coconut source)
                return self / extended(_coconut_case_other_9)  #116 (line in Coconut source)
            _coconut_case_item_5 = other  #117 (line in Coconut source)
            if _coconut.isinstance(self, Finite) and _coconut.bool():  #117 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, Finite)  #117 (line in Coconut source)
                x = self.x  #117 (line in Coconut source)
                _coconut_case_y_0 = _coconut_case_item_5.x  #117 (line in Coconut source)
                return Finite(x / _coconut_case_y_0)  #117 (line in Coconut source)
            if _coconut.isinstance(other, Finite):  #118 (line in Coconut source)
                _coconut_case_self_3 = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_case_y_1 = other.x  #118 (line in Coconut source)
                if _coconut_case_y_1 == 0:  #119 (line in Coconut source)
                    raise ZeroDivisionError("division of an infinity by zero")  #120 (line in Coconut source)
                return _coconut_case_self_3 if _coconut_case_y_1 > 0 else -_coconut_case_self_3  #121 (line in Coconut source)
            _coconut_case_self_4 = _coconut_sentinel  #122 (line in Coconut source)
            return _coconut_case_self_4 * 0  #122 (line in Coconut source)

    else:  #114 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'T.Any', "return": 'Extended[T.Any]'}, classdict=_coconut.locals())  #114 (line in Coconut source)
        def __truediv__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #114 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #114 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #114 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
            if not _coconut_match_check_8:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #116 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #116 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_68  #116 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_69  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_8 = True  #116 (line in Coconut source)
                if _coconut_match_check_8:  #116 (line in Coconut source)
                    self = _coconut_match_set_name_self  #116 (line in Coconut source)
                    other = _coconut_match_set_name_other  #116 (line in Coconut source)
                    if not (isinstance)(other, _kinds):  #116 (line in Coconut source)

                        return self / extended(other)  #116 (line in Coconut source)
                    else:  #116 (line in Coconut source)
                        _coconut_match_check_8 = False  #116 (line in Coconut source)

            if not _coconut_match_check_8:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
                if _coconut_match_args_len == 2:  #117 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #117 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[1]  #117 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_70, Finite)) and (_coconut.isinstance(_coconut_match_temp_71, Finite)):  #117 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_data_fields(_coconut_match_temp_70, Finite, 'Finite', 1)  #117 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_data_fields(_coconut_match_temp_71, Finite, 'Finite', 1)  #117 (line in Coconut source)
                        if (_coconut_match_temp_72 is not None) and (_coconut_match_temp_73 is not None):  #117 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_72[0]  #117 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_73[0]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_8 = True  #117 (line in Coconut source)
                if _coconut_match_check_8:  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)
                    y = _coconut_match_set_name_y  #117 (line in Coconut source)

                    return Finite(x / y)  #117 (line in Coconut source)

            if not _coconut_match_check_8:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #118 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_74, Finite):  #118 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_data_fields(_coconut_match_temp_74, Finite, 'Finite', 1)  #118 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_75[0]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_8 = True  #118 (line in Coconut source)
                if _coconut_match_check_8:  #118 (line in Coconut source)
                    self = _coconut_match_set_name_self  #118 (line in Coconut source)
                    y = _coconut_match_set_name_y  #118 (line in Coconut source)

                    if y == 0:  #119 (line in Coconut source)
                        raise ZeroDivisionError("division of an infinity by zero")  #120 (line in Coconut source)
                    return self if y > 0 else -self  #121 (line in Coconut source)

            if not _coconut_match_check_8:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_8 = True  #122 (line in Coconut source)
                if _coconut_match_check_8:  #122 (line in Coconut source)
                    self = _coconut_match_set_name_self  #122 (line in Coconut source)

                    return self * 0  #122 (line in Coconut source)


            if _coconut_match_check_8 is False:  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __truediv__', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




    def __rtruediv__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]], other: T.Any) -> Extended[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
        return extended(other) / self  #124 (line in Coconut source)


    if TYPE_CHECKING:  #126 (line in Coconut source)
        def __abs__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]]) -> Extended[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)

            if _coconut.isinstance(self, Finite):  # type: ignore  #128 (line in Coconut source)
                x = self.x  # type: ignore  #128 (line in Coconut source)
                return Finite(abs(x))  # type: ignore  #128 (line in Coconut source)
            return PosInf()  #129 (line in Coconut source)

    else:  #126 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Extended[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #126 (line in Coconut source)
        def __abs__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #126 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #126 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if not _coconut_match_check_9:  # type: ignore  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  # type: ignore  #128 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  # type: ignore  #128 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, Finite):  # type: ignore  #128 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_data_fields(_coconut_match_temp_76, Finite, 'Finite', 1)  # type: ignore  #128 (line in Coconut source)
                        if _coconut_match_temp_77 is not None:  # type: ignore  #128 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_77[0]  # type: ignore  #128 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #128 (line in Coconut source)
                                _coconut_match_check_9 = True  # type: ignore  #128 (line in Coconut source)
                if _coconut_match_check_9:  # type: ignore  #128 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #128 (line in Coconut source)

                    return Finite(abs(x))  # type: ignore  #128 (line in Coconut source)

            if not _coconut_match_check_9:  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_9 = True  #129 (line in Coconut source)
                if _coconut_match_check_9:  #129 (line in Coconut source)

                    return PosInf()  #129 (line in Coconut source)


            if _coconut_match_check_9 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __abs__', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




    if TYPE_CHECKING:  #131 (line in Coconut source)
        def __signum__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]]) -> Extended[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #131 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #131 (line in Coconut source)
                if _coconut.isinstance(self, NegInf) or _coconut.isinstance(self, Finite) or _coconut.isinstance(self, PosInf):  #131 (line in Coconut source)
                    pass  #131 (line in Coconut source)
                else:  #131 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #131 (line in Coconut source)
            if _coconut.isinstance(self, NegInf):  #133 (line in Coconut source)
                return Finite(-1)  #133 (line in Coconut source)
            if _coconut.isinstance(self, Finite):  # type: ignore  #134 (line in Coconut source)
                x = self.x  # type: ignore  #134 (line in Coconut source)
                return Finite(signum(x))  # type: ignore  #134 (line in Coconut source)
            if _coconut.isinstance(self, PosInf):  #135 (line in Coconut source)
                return Finite(1)  #135 (line in Coconut source)

            raise _coconut.NotImplementedError  #131 (line in Coconut source)
    else:  #131 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Extended[T.Any]'}, classdict=_coconut.locals())  #131 (line in Coconut source)
        def __signum__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #131 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #131 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #131 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
            if not _coconut_match_check_10:  #133 (line in Coconut source)
                if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[0]  #133 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_78, NegInf):  #133 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_data_fields(_coconut_match_temp_78, NegInf, 'NegInf', 0)  #133 (line in Coconut source)
                        if _coconut_match_temp_79 is not None:  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_10 = True  #133 (line in Coconut source)
                if _coconut_match_check_10:  #133 (line in Coconut source)

                    return Finite(-1)  #133 (line in Coconut source)

            if not _coconut_match_check_10:  # type: ignore  #134 (line in Coconut source)
                if _coconut_match_args_len == 1:  # type: ignore  #134 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[0]  # type: ignore  #134 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_80, Finite):  # type: ignore  #134 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_data_fields(_coconut_match_temp_80, Finite, 'Finite', 1)  # type: ignore  #134 (line in Coconut source)
                        if _coconut_match_temp_81 is not None:  # type: ignore  #134 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_81[0]  # type: ignore  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #134 (line in Coconut source)
                                _coconut_match_check_10 = True  # type: ignore  #134 (line in Coconut source)
                if _coconut_match_check_10:  # type: ignore  #134 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #134 (line in Coconut source)

                    return Finite(signum(x))  # type: ignore  #134 (line in Coconut source)

            if not _coconut_match_check_10:  #135 (line in Coconut source)
                if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[0]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_82, PosInf):  #135 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_data_fields(_coconut_match_temp_82, PosInf, 'PosInf', 0)  #135 (line in Coconut source)
                        if _coconut_match_temp_83 is not None:  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_10 = True  #135 (line in Coconut source)
                if _coconut_match_check_10:  #135 (line in Coconut source)

                    return Finite(1)  #135 (line in Coconut source)


            if _coconut_match_check_10 is False:  #131 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __signum__', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)




    @_coconut_tco  #137 (line in Coconut source)
    def __isInfinite__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]]) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
        return _coconut_tail_call_of(isInfinite)(self)  #137 (line in Coconut source)


    def __isNaN__(self: _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]]) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
        return False  #139 (line in Coconut source)


    @staticmethod  #141 (line in Coconut source)
    def __minBound__() -> Extended[T.Any]:  #142 (line in Coconut source)
        return NegInf()  #142 (line in Coconut source)


    @staticmethod  #144 (line in Coconut source)
    def __maxBound__() -> Extended[T.Any]:  #145 (line in Coconut source)
        return PosInf()  #145 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #22 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_NegInf(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.collections.namedtuple("NegInf", ())):  #29 (line in Coconut source)
        pass  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_data_fields_NegInf = _coconut.collections.namedtuple("NegInf", ())  #29 (line in Coconut source)
class NegInf(_coconut_union_Extended[_coconut_typevar_A_0], _coconut_data_fields_NegInf, _coconut.union_variant, FloatingNumber):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #29 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #29 (line in Coconut source)
        __iter_getitem__ = None  #29 (line in Coconut source)

    def _order(self) -> T.Any:  #30 (line in Coconut source)
        return (-1,)  #30 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #30 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_Finite(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('x',)  #32 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Finite(_coconut.NamedTuple("Finite", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class Finite(_coconut_union_Extended[_coconut_typevar_A_0], _coconut_data_fields_Finite[_coconut_typevar_A_0], _coconut.union_variant, FloatingNumber):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('x',)  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        x: _coconut_typevar_A_0  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #32 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #32 (line in Coconut source)
        __iter_getitem__ = None  #32 (line in Coconut source)

    def _order(self) -> T.Any:  #33 (line in Coconut source)
        return (0, self.x)  #33 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #33 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_PosInf(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.collections.namedtuple("PosInf", ())):  #35 (line in Coconut source)
        pass  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_data_fields_PosInf = _coconut.collections.namedtuple("PosInf", ())  #35 (line in Coconut source)
class PosInf(_coconut_union_Extended[_coconut_typevar_A_0], _coconut_data_fields_PosInf, _coconut.union_variant, FloatingNumber):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #35 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #35 (line in Coconut source)
        __iter_getitem__ = None  #35 (line in Coconut source)

    def _order(self) -> T.Any:  #36 (line in Coconut source)
        return (1,)  #36 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #36 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Extended: _coconut.typing.TypeAlias = _coconut.typing.Union[NegInf[_coconut_typevar_A_0], Finite[_coconut_typevar_A_0], PosInf[_coconut_typevar_A_0]]  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_Extended.__union_variants__ = (NegInf, Finite, PosInf)  #22 (line in Coconut source)
    _coconut_union_Extended.__union__ = _coconut_union_Extended  #22 (line in Coconut source)
    Extended = _coconut_union_Extended  #22 (line in Coconut source)

_kinds = (NegInf, Finite, PosInf)  #148 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #151 (line in Coconut source)
    def extended(x: _coconut.typing.Union[Extended[_coconut_typevar_A_1], _coconut_typevar_A_1]) -> Extended[_coconut_typevar_A_1]:  #151 (line in Coconut source)
        """
    extended(x) is x if it's an Extended, and otherwise the Extended for it:
    Finite(x), or an infinity for a float's. (In Haskell, number literals do this,
    and fromRealFloat.) A nan isn't a number, so it's an error.
    """  #151 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(_kinds, _coconut.typing.cast(_kinds, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #158 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #158 (line in Coconut source)
            _coconut_case_x_4 = x  #158 (line in Coconut source)
            return _coconut_case_x_4  #158 (line in Coconut source)
        if _coconut.isinstance(x, float):  #159 (line in Coconut source)
            _coconut_case_x_5 = x  #159 (line in Coconut source)
            if _math.isnan(_coconut_case_x_5):  #159 (line in Coconut source)
                raise ValueError("fromRealFloat: argument should not be NaN")  #160 (line in Coconut source)
        if _coconut.isinstance(x, float):  #161 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #161 (line in Coconut source)
            if _math.isinf(_coconut_case_x_6):  #161 (line in Coconut source)
                return PosInf() if _coconut_case_x_6 > 0 else NegInf()  #161 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #162 (line in Coconut source)
        return Finite(_coconut_case_x_7)  #162 (line in Coconut source)


#: inf :: Extended r
else:  #151 (line in Coconut source)
    @_coconut_match_params('0 x')  #151 (line in Coconut source)
    def extended(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """
    extended(x) is x if it's an Extended, and otherwise the Extended for it:
    Finite(x), or an infinity for a float's. (In Haskell, number literals do this,
    and fromRealFloat.) A nan isn't a number, so it's an error.
    """  #151 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #151 (line in Coconut source)
        if not _coconut_match_check_11:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_84, _kinds):  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_84  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_11 = True  #158 (line in Coconut source)
            if _coconut_match_check_11:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)

                return x  #158 (line in Coconut source)

        if not _coconut_match_check_11:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_85, float):  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_85  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_11 = True  #159 (line in Coconut source)
            if _coconut_match_check_11:  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  #159 (line in Coconut source)
                if _math.isnan(x):  #159 (line in Coconut source)

                    raise ValueError("fromRealFloat: argument should not be NaN")  #160 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut_match_check_11 = False  #159 (line in Coconut source)

        if not _coconut_match_check_11:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_86, float):  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_86  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_11 = True  #161 (line in Coconut source)
            if _coconut_match_check_11:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)
                if _math.isinf(x):  #161 (line in Coconut source)

                    return PosInf() if x > 0 else NegInf()  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_11 = False  #161 (line in Coconut source)

        if not _coconut_match_check_11:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_87  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_11 = True  #162 (line in Coconut source)
            if _coconut_match_check_11:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)

                return Finite(x)  #162 (line in Coconut source)




        if _coconut_match_check_11 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def extended[A]', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)




inf: Extended[T.Any] = PosInf()  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


def isFinite(x: Extended[T.Any]) -> bool:  #169 (line in Coconut source)
    """
    isFinite :: Extended r -> Bool
    """  #172 (line in Coconut source)
    return (_coconut.isinstance)(x, Finite)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFinite)  #169 (line in Coconut source)


def isInfinite(x: Extended[T.Any]) -> bool:  #176 (line in Coconut source)
    """
    isInfinite :: Extended r -> Bool
    """  #179 (line in Coconut source)
    return not isFinite(x)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfinite)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def fromRealFloat(x: float) -> Extended[float]:  #183 (line in Coconut source)
    """
    fromRealFloat :: RealFloat r => r -> Extended r
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(extended)(x)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRealFloat)  #183 (line in Coconut source)


def toRealFloat(x: Extended[T.Any]) -> float:  #190 (line in Coconut source)
    """
    toRealFloat :: RealFloat r => Extended r -> r
    """  #193 (line in Coconut source)
    return float(x)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRealFloat)  #190 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "Extended",  #198 (line in Coconut source)
    "NegInf",  #199 (line in Coconut source)
    "Finite",  #200 (line in Coconut source)
    "PosInf",  #201 (line in Coconut source)
    "extended",  #202 (line in Coconut source)
    "inf",  #203 (line in Coconut source)
    "isFinite",  #204 (line in Coconut source)
    "isInfinite",  #205 (line in Coconut source)
    "fromRealFloat",  #206 (line in Coconut source)
    "toRealFloat"]  #207 (line in Coconut source)
