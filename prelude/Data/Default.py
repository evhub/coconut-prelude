#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e7f3b17

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/Default.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Default (the data-default package): a type's default value, such as for
options that only some of are given.

    data Options(width: int, title: Maybe[str], tags: str[], verbose: bool = True)

    def_(Options) == Options(0, nothing, [], True)
    def_(Options)._replace(width=80)

A data type's default has the defaults of its fields: the ones they're given,
or else their types'. For another, define __def__, a static or class method
(or an @instance), which is given the type's arguments. A Monoid's default is
its mempty.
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
from collections import abc as _abc  #17 (line in Coconut source)
from fractions import Fraction as _Fraction  #18 (line in Coconut source)

from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.types import EQ  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Ordering  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.typevars import TypeForm  #22 (line in Coconut source)
from prelude.util import field_defaults  #23 (line in Coconut source)
from prelude.util import field_types  #23 (line in Coconut source)
from prelude.util import type_parts  #23 (line in Coconut source)


# (def is a keyword)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)

@_coconut_tco  #31 (line in Coconut source)
def def_(tp: TypeForm[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #27 (line in Coconut source)
    """
    def :: Default a => a
    -- of the type tp
    """  #31 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #33 (line in Coconut source)


    return _coconut_tail_call_of(_default)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(def_)  #27 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _default(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> T.Any:  #36 (line in Coconut source)

        _coconut_case_origin_0 = origin  #38 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__def__"):  #42 (line in Coconut source)
            return method(_coconut_case_origin_0, "__def__")(*args)  #43 (line in Coconut source)
        # (as Haskell's monoids do)
        _coconut_case_origin_1 = _coconut_sentinel  #45 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__mempty__"):  #45 (line in Coconut source)
            return method(_coconut_case_origin_1, "__mempty__")()  #45 (line in Coconut source)
        if origin is None:  #46 (line in Coconut source)
            return None  #46 (line in Coconut source)
        _coconut_case_item_0 = origin  #47 (line in Coconut source)
        if _coconut.bool():  #47 (line in Coconut source)
            if type(None) in args:  #47 (line in Coconut source)
                return None  #47 (line in Coconut source)
        if _coconut.bool():  #48 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #48 (line in Coconut source)
            return def_(_coconut_case_args_0[0])  #48 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #49 (line in Coconut source)
        if _coconut_case_origin_2 is Maybe or _coconut_case_origin_2 is Just:  #49 (line in Coconut source)
            return nothing  #49 (line in Coconut source)
        _coconut_case_item_1 = origin  #50 (line in Coconut source)
        if _coconut.bool():  #50 (line in Coconut source)
            return EQ()  #50 (line in Coconut source)
        _coconut_case_item_2 = origin  #51 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #51 (line in Coconut source)
        _coconut_case_item_3 = args  #51 (line in Coconut source)
        if _coconut.bool():  #51 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #51 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            return ()  #51 (line in Coconut source)
        _coconut_case_item_5 = origin  #52 (line in Coconut source)
        if _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #52 (line in Coconut source)
            return tuple(map(def_, _coconut_case_args_1))  #52 (line in Coconut source)
        if _coconut.bool():  #53 (line in Coconut source)
            _coconut_case_args_2 = _coconut_sentinel  #53 (line in Coconut source)
            return const(def_(_coconut_case_args_2[-1]))  #53 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #54 (line in Coconut source)
        if _coconut_case_origin_3 in (_abc.Sequence, _abc.Iterable):  #54 (line in Coconut source)
            return []  #54 (line in Coconut source)
        if _coconut.bool():  #55 (line in Coconut source)
            return _coconut_frozendict()  #55 (line in Coconut source)
        if _coconut.bool():  #56 (line in Coconut source)
            return frozenset()  #56 (line in Coconut source)
        # (int, str, list, dict, Word8, Fixed, ... are all zero or empty when made from nothing)
        _coconut_case_origin_4 = _coconut_sentinel  #58 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_4, type) and (issubclass)(_coconut_case_origin_4, (  #58 (line in Coconut source)
            int,  #59 (line in Coconut source)
            float,  #60 (line in Coconut source)
            complex,  #61 (line in Coconut source)
            str,  #62 (line in Coconut source)
            bytes,  #63 (line in Coconut source)
            list,  #64 (line in Coconut source)
            dict,  #65 (line in Coconut source)
            set,  #66 (line in Coconut source)
            frozenset,  #67 (line in Coconut source)
            _Fraction,  #68 (line in Coconut source)
            type(None))):  #69 (line in Coconut source)
            return _coconut_case_origin_4()  #58 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_3 = _coconut_sentinel  #71 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_5, "_fields"):  #71 (line in Coconut source)
            return _coconut_case_origin_5(*(field_defaults(_coconut_case_origin_5)[name] if name in field_defaults(_coconut_case_origin_5) else def_(  #72 (line in Coconut source)
                    field_type)  #73 (line in Coconut source)
                for name, field_type in field_types(_coconut_case_origin_5, _coconut_case_args_3).items()))  #75 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #77 (line in Coconut source)
        raise TypeError(f"no Default instance for {getattr(_coconut_case_origin_6, '__name__', _coconut_case_origin_6)}")  #78 (line in Coconut source)


else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('3 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'T.Any'})  #36 (line in Coconut source)
    def _default(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #38 (line in Coconut source)
                args = _coconut_match_set_name_args  #38 (line in Coconut source)
                if (defines)(origin, "__def__"):  #42 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__def__"))(*args)  #43 (line in Coconut source)

                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #45 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #45 (line in Coconut source)
                if (defines)(origin, "__mempty__"):  #45 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__mempty__"))()  #45 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut_match_check_0 = False  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if _coconut_match_args_len == 3:  #46 (line in Coconut source)
                if _coconut_match_args[0] is None:  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)

                return None  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #47 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                args = _coconut_match_set_name_args  #47 (line in Coconut source)
                if type(None) in args:  #47 (line in Coconut source)

                    return None  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    _coconut_match_check_0 = False  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #48 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                args = _coconut_match_set_name_args  #48 (line in Coconut source)

                return _coconut_tail_call_of(def_)(args[0])  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #49 (line in Coconut source)
                if origin is Maybe or origin is Just:  #49 (line in Coconut source)

                    return nothing  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 3:  #50 (line in Coconut source)
                if _coconut_match_args[0] == Ordering:  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)

                return _coconut_tail_call_of(EQ)()  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 3:  #51 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #51 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[1] == Ellipsis):  #51 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #51 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #51 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                return ()  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #52 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                args = _coconut_match_set_name_args  #52 (line in Coconut source)

                return tuple(map(def_, args))  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #53 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                args = _coconut_match_set_name_args  #53 (line in Coconut source)

                return const(def_(args[-1]))  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #54 (line in Coconut source)
                if origin in (_abc.Sequence, _abc.Iterable):  #54 (line in Coconut source)

                    return []  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_0 = False  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 3:  #55 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Mapping:  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)

                return _coconut_frozendict()  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 3:  #56 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Set:  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)

                return frozenset()  #56 (line in Coconut source)


        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #58 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, (  #58 (line in Coconut source)
                    int,  #59 (line in Coconut source)
                    float,  #60 (line in Coconut source)
                    complex,  #61 (line in Coconut source)
                    str,  #62 (line in Coconut source)
                    bytes,  #63 (line in Coconut source)
                    list,  #64 (line in Coconut source)
                    dict,  #65 (line in Coconut source)
                    set,  #66 (line in Coconut source)
                    frozenset,  #67 (line in Coconut source)
                    _Fraction,  #68 (line in Coconut source)
                    type(None))):  #69 (line in Coconut source)

                    return _coconut_tail_call_of(origin)()  #58 (line in Coconut source)
                else:  #58 (line in Coconut source)
                    _coconut_match_check_0 = False  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #71 (line in Coconut source)
                args = _coconut_match_set_name_args  #71 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #71 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(*(  #71 (line in Coconut source)
                        field_defaults(origin)[name] if name in field_defaults(origin) else def_(  #72 (line in Coconut source)
                            field_type)  #73 (line in Coconut source)
                        for name, field_type in field_types(origin, args).items()))  #75 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut_match_check_0 = False  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #77 (line in Coconut source)

                raise TypeError(f"no Default instance for {getattr(origin, '__name__', origin)}")  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




__all__ = [  #81 (line in Coconut source)
    "def_",]  #82 (line in Coconut source)
