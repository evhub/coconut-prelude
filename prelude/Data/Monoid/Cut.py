#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5272beea

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Data/Monoid/Cut.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Cut (the monoid-extras package): a monoid that can be cut, which
loses everything between the first cut and the last.

    Uncut("abc") <> cut <> Uncut("x") <> cut <> Uncut("de") == Cuts("abc", "de")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.util import deriving  #9 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #12 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Cut: 'Cut[_coconut.typing.Any]'  #12 (line in Coconut source)
class _coconut_union_Cut(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_M_0]):  #12 (line in Coconut source)
    """
    data Cut m = Uncut m | m :||: m
    -- Cuts is :||:, what's before the first cut and after the last
    """  #16 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Cut[_coconut.typing.Any]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Cut[_coconut.typing.Any]]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('Uncut', 'Cuts')  #12 (line in Coconut source)

    if TYPE_CHECKING:  #20 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Uncut[_coconut_typevar_M_0], Cuts[_coconut_typevar_M_0]], other: Cut[_coconut_typevar_M_0]) -> Cut[_coconut_typevar_M_0]:  # pyright: ignore[reportGeneralTypeIssues]  #20 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #20 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[Uncut[_coconut_typevar_M_0], Cuts[_coconut_typevar_M_0]], other: Cut[_coconut_typevar_M_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #20 (line in Coconut source)
            if _coconut.isinstance(self, Uncut):  #20 (line in Coconut source)
                if _coconut.isinstance(other, Uncut) or _coconut.isinstance(other, Cuts):  #20 (line in Coconut source)
                    pass  #20 (line in Coconut source)
                else:  #20 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #20 (line in Coconut source)
            elif _coconut.isinstance(self, Cuts):  #20 (line in Coconut source)
                _coconut.match_unhandled(self)  #20 (line in Coconut source)
                if _coconut.isinstance(other, Uncut) or _coconut.isinstance(other, Cuts):  #20 (line in Coconut source)
                    pass  #20 (line in Coconut source)
                else:  #20 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #20 (line in Coconut source)
            else:  #20 (line in Coconut source)
                _coconut.match_must_be_total(self)  #20 (line in Coconut source)

    else:  #20 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Cut[_coconut_typevar_M_0]', "return": 'Cut[_coconut_typevar_M_0]'}, classdict=_coconut.locals())  #20 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #20 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #20 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #20 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #20 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #20 (line in Coconut source)
            if TYPE_CHECKING:  #20 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #20 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #20 (line in Coconut source)
            if not _coconut_match_check_0:  #22 (line in Coconut source)
                if TYPE_CHECKING:  #22 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #22 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #22 (line in Coconut source)
                    x = _coconut_sentinel  #22 (line in Coconut source)
                    y = _coconut_sentinel  #22 (line in Coconut source)
                if _coconut_match_args_len == 2:  #22 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #22 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #22 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, Uncut)) and (_coconut.isinstance(_coconut_match_temp_1, Uncut)):  #22 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Uncut and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Uncut, 'Uncut', 1)  #22 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Uncut and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Uncut, 'Uncut', 1)  #22 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #22 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #22 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #22 (line in Coconut source)
                            if not _coconut_match_kwargs:  #22 (line in Coconut source)
                                _coconut_match_check_0 = True  #22 (line in Coconut source)
                if _coconut_match_check_0:  #22 (line in Coconut source)
                    x = _coconut_match_set_name_x  #22 (line in Coconut source)
                    y = _coconut_match_set_name_y  #22 (line in Coconut source)

                    return Uncut(mappend(x, y))  #22 (line in Coconut source)

            if not _coconut_match_check_0:  #23 (line in Coconut source)
                if TYPE_CHECKING:  #23 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #23 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #23 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_sentinel  #23 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_sentinel  #23 (line in Coconut source)
                    x = _coconut_sentinel  #23 (line in Coconut source)
                    before = _coconut_sentinel  #23 (line in Coconut source)
                    after = _coconut_sentinel  #23 (line in Coconut source)
                if _coconut_match_args_len == 2:  #23 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #23 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #23 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, Uncut)) and (_coconut.isinstance(_coconut_match_temp_5, Cuts)):  #23 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Uncut and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Uncut, 'Uncut', 1)  #23 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Cuts and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, Cuts, 'Cuts', 2)  #23 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #23 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #23 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_7[0]  #23 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_7[1]  #23 (line in Coconut source)
                            if not _coconut_match_kwargs:  #23 (line in Coconut source)
                                _coconut_match_check_0 = True  #23 (line in Coconut source)
                if _coconut_match_check_0:  #23 (line in Coconut source)
                    x = _coconut_match_set_name_x  #23 (line in Coconut source)
                    before = _coconut_match_set_name_before  #23 (line in Coconut source)
                    after = _coconut_match_set_name_after  #23 (line in Coconut source)

                    return Cuts(mappend(x, before), after)  #23 (line in Coconut source)

            if not _coconut_match_check_0:  #24 (line in Coconut source)
                if TYPE_CHECKING:  #24 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #24 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_sentinel  #24 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_sentinel  #24 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #24 (line in Coconut source)
                    before = _coconut_sentinel  #24 (line in Coconut source)
                    after = _coconut_sentinel  #24 (line in Coconut source)
                    y = _coconut_sentinel  #24 (line in Coconut source)
                if _coconut_match_args_len == 2:  #24 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #24 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #24 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_8, Cuts)) and (_coconut.isinstance(_coconut_match_temp_9, Uncut)):  #24 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Cuts and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Cuts, 'Cuts', 2)  #24 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Uncut and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Uncut, 'Uncut', 1)  #24 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #24 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_10[0]  #24 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_10[1]  #24 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_11[0]  #24 (line in Coconut source)
                            if not _coconut_match_kwargs:  #24 (line in Coconut source)
                                _coconut_match_check_0 = True  #24 (line in Coconut source)
                if _coconut_match_check_0:  #24 (line in Coconut source)
                    before = _coconut_match_set_name_before  #24 (line in Coconut source)
                    after = _coconut_match_set_name_after  #24 (line in Coconut source)
                    y = _coconut_match_set_name_y  #24 (line in Coconut source)

                    return Cuts(before, mappend(after, y))  #24 (line in Coconut source)

            if not _coconut_match_check_0:  #25 (line in Coconut source)
                if TYPE_CHECKING:  #25 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #25 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_sentinel  #25 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_sentinel  #25 (line in Coconut source)
                    before = _coconut_sentinel  #25 (line in Coconut source)
                    after = _coconut_sentinel  #25 (line in Coconut source)
                if _coconut_match_args_len == 2:  #25 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #25 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #25 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, Cuts)) and (_coconut.isinstance(_coconut_match_temp_13, Cuts)):  #25 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Cuts and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Cuts, 'Cuts', 2)  #25 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Cuts and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, Cuts, 'Cuts', 2)  #25 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #25 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_14[0]  #25 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_15[1]  #25 (line in Coconut source)
                            if not _coconut_match_kwargs:  #25 (line in Coconut source)
                                _coconut_match_check_0 = True  #25 (line in Coconut source)
                if _coconut_match_check_0:  #25 (line in Coconut source)
                    before = _coconut_match_set_name_before  #25 (line in Coconut source)
                    after = _coconut_match_set_name_after  #25 (line in Coconut source)

                    return Cuts(before, after)  #25 (line in Coconut source)


            if _coconut_match_check_0 is False:  #20 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)




    @staticmethod  #27 (line in Coconut source)
    def __mempty__() -> Cut:  #28 (line in Coconut source)
        return Uncut(mempty)  #28 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #12 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Cut'))(_coconut_union_Cut)  #12 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Uncut(_coconut.typing.Tuple['_coconut_typevar_M_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0]):  #17 (line in Coconut source)
        __match_args__ = ('value',)  #17 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_M_0'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def value(self) -> '_coconut_typevar_M_0':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_Uncut(_coconut.typing.NamedTuple("Uncut", [("value", '_coconut_typevar_M_0')]), _coconut.typing.Generic[_coconut_typevar_M_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class Uncut(_coconut_union_Cut[_coconut_typevar_M_0], _coconut_data_fields_Uncut[_coconut_typevar_M_0], _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('value',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        value: _coconut_typevar_M_0  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Cuts(_coconut.typing.Tuple['_coconut_typevar_M_0', '_coconut_typevar_M_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0]):  #18 (line in Coconut source)
        __match_args__ = ('before', 'after')  #18 (line in Coconut source)
        def __new__(cls, before: '_coconut_typevar_M_0', after: '_coconut_typevar_M_0'):  #18 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def before(self) -> '_coconut_typevar_M_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def after(self) -> '_coconut_typevar_M_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Cuts(_coconut.typing.NamedTuple("Cuts", [("before", '_coconut_typevar_M_0'), ("after", '_coconut_typevar_M_0')]), _coconut.typing.Generic[_coconut_typevar_M_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Cuts(_coconut_union_Cut[_coconut_typevar_M_0], _coconut_data_fields_Cuts[_coconut_typevar_M_0], _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('before', 'after')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        before: _coconut_typevar_M_0  #18 (line in Coconut source)
        after: _coconut_typevar_M_0  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #18 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    Cut = _coconut.typing.Union[Uncut[_coconut_typevar_M_0], Cuts[_coconut_typevar_M_0]]  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_Cut.__union_variants__ = (Uncut, Cuts)  #12 (line in Coconut source)
    _coconut_union_Cut.__union__ = _coconut_union_Cut  #12 (line in Coconut source)
    Cut = _coconut_union_Cut  #12 (line in Coconut source)

deriving("Read", "Functor", "Foldable", "Traversable")(Cut)  #31 (line in Coconut source)

#: cut :: Monoid m => Cut m
cut = Cuts(mempty, mempty)  #34 (line in Coconut source)


__all__ = ["Cut", "Uncut", "Cuts", "cut"]  #37 (line in Coconut source)
