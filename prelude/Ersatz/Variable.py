#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcbfcaa1e

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Ersatz/Variable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Variable: making variables that a solver finds the values of.

exists and forall_ take the type to make: Bit, one of Ersatz.Bits' numbers, a
tuple type of those (type (Bit; Bit4)), or a data type whose fields are. For
another type, define a static __literally__ method, which takes an action that
makes one literal, and returns an action that makes your type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.instances import noInstance  #13 (line in Coconut source)
from prelude.Control.Monad.State import State  #14 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #15 (line in Coconut source)
from prelude.Ersatz.Bit import Var  #15 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import Literal  #16 (line in Coconut source)
from prelude.Ersatz.Problem import literalExists  #17 (line in Coconut source)
from prelude.Ersatz.Problem import literalForall  #17 (line in Coconut source)
from prelude.typevars import TypeForm  #18 (line in Coconut source)
from prelude.util import field_types  #19 (line in Coconut source)
from prelude.util import type_parts  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def literally(tp: TypeForm[_coconut_typevar_A_0], one: State[T.Any, Literal]) -> State[T.Any, _coconut_typevar_A_0]:  #22 (line in Coconut source)
    """
    literally :: (Variable t, MonadSAT s m) => m Literal -> m t
    -- a tp, whose literals are each made by an action
    """  #26 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #28 (line in Coconut source)


    return _coconut_tail_call_of(_literally)(_coconut_where_origin_0, _coconut_where_args_0, one)  #27 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(literally)  #22 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def _literally(origin: T.Any, args: T.Tuple[T.Any, ...], one: State[T.Any, Literal]) -> T.Any:  #31 (line in Coconut source)

        _coconut_case_tp_0 = origin  #33 (line in Coconut source)
        if _coconut_case_tp_0 is Literal:  #33 (line in Coconut source)
            return one  #33 (line in Coconut source)
        _coconut_case_tp_1 = origin  #34 (line in Coconut source)
        if _coconut_case_tp_1 is Bit:  #34 (line in Coconut source)
            return one.__fmap__(Var)  #34 (line in Coconut source)
        _coconut_case_tp_2 = origin  #35 (line in Coconut source)
        if (defines)(_coconut_case_tp_2, "__literally__"):  #35 (line in Coconut source)
            return method(_coconut_case_tp_2, "__literally__")(one)  #35 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #36 (line in Coconut source)
        if _coconut_case_tp_3 is tuple:  #36 (line in Coconut source)
            return _several(one, args, lambda *fields: fields)  #36 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #37 (line in Coconut source)
        if (hasattr)(_coconut_case_tp_4, "_fields"):  #37 (line in Coconut source)
            return _several(  #37 (line in Coconut source)
                one, tuple(field_types(_coconut_case_tp_4, args).values()), _coconut_case_tp_4)  #38 (line in Coconut source)
        _coconut_case_tp_5 = _coconut_sentinel  #40 (line in Coconut source)
        return noInstance("Variable", _coconut_case_tp_5)  #40 (line in Coconut source)


else:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    @_coconut_match_params('1 origin, args, one', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "one": 'State[T.Any, Literal]', "return": 'T.Any'})  #31 (line in Coconut source)
    def _literally(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #31 (line in Coconut source)
        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #33 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #33 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_0  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #33 (line in Coconut source)
                one = _coconut_match_set_name_one  #33 (line in Coconut source)
                if tp is Literal:  #33 (line in Coconut source)

                    return one  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut_match_check_0 = False  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #34 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_1  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #34 (line in Coconut source)
                one = _coconut_match_set_name_one  #34 (line in Coconut source)
                if tp is Bit:  #34 (line in Coconut source)

                    return _coconut_tail_call_of(one.__fmap__)(Var)  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #35 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_2  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #35 (line in Coconut source)
                one = _coconut_match_set_name_one  #35 (line in Coconut source)
                if (defines)(tp, "__literally__"):  #35 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__literally__"))(one)  #35 (line in Coconut source)
                else:  #35 (line in Coconut source)
                    _coconut_match_check_0 = False  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #36 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #36 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #36 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #36 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_4  #36 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_5  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #36 (line in Coconut source)
                args = _coconut_match_set_name_args  #36 (line in Coconut source)
                one = _coconut_match_set_name_one  #36 (line in Coconut source)
                if tp is tuple:  #36 (line in Coconut source)

                    return _coconut_tail_call_of(_several)(one, args, lambda *fields: fields)  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut_match_check_0 = False  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #37 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #37 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #37 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #37 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_7  #37 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_8  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #37 (line in Coconut source)
                args = _coconut_match_set_name_args  #37 (line in Coconut source)
                one = _coconut_match_set_name_one  #37 (line in Coconut source)
                if (hasattr)(tp, "_fields"):  #37 (line in Coconut source)

                    return _coconut_tail_call_of(_several)(  #37 (line in Coconut source)
                        one, tuple(field_types(tp, args).values()), tp)  #38 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #40 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Variable", tp)  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #31 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _literally', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)




@_coconut_tco  #43 (line in Coconut source)
def _several(  #43 (line in Coconut source)
    one: State[T.Any, Literal],  #44 (line in Coconut source)
    types: T.Tuple[T.Any, ...],  #45 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any]  #46 (line in Coconut source)
    ) -> State[T.Any, T.Any]:  #47 (line in Coconut source)
    if not types:  #48 (line in Coconut source)
        return _coconut_tail_call_of(State.__pure__)(func())  #48 (line in Coconut source)
    return _coconut_tail_call_of(traverse(_coconut_complex_partial(literally, {1: one}, 2, ()), types).__fmap__)(lambda fields: func(*fields))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_several)  #43 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def exists(tp: TypeForm[_coconut_typevar_A_1]) -> State[T.Any, _coconut_typevar_A_1]:  #53 (line in Coconut source)
    """
    exists :: (Variable a, MonadSAT s m) => m a
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(literally)(tp, literalExists)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #53 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def forall_(tp: TypeForm[_coconut_typevar_A_2]) -> State[T.Any, _coconut_typevar_A_2]:  #60 (line in Coconut source)
    """
    forall_ :: (Variable a, MonadQSAT s m) => m a
    -- a value that isn't the solver's to choose: whichever one it is, there have to be values
    -- of the variables that are made after it
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(literally)(tp, literalForall)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forall_)  #60 (line in Coconut source)


__all__ = ["literally", "exists", "forall_"]  #69 (line in Coconut source)
