#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x864f3996

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/Data/Align.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Align: Data.Semialign plus nil, the identity of align (the semialign
package). nil is a placeholder, like mempty, that becomes [], Nothing, or an
empty Map once it meets a value of that type:

    align(nil, [1, 2]) == [That(1), That(2)]

Types can define a static __nil__ method to say what their nil is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #12 (line in Coconut source)

from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.classes import Polymorphic  #15 (line in Coconut source)
from prelude.base.classes import rebuild  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.Data.Semialign import align  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import alignWith  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import salign  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import padZip  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import padZipWith  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import lpadZip  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import lpadZipWith  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import rpadZip  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import rpadZipWith  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import unalign  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import unalignWith  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Semialign import _is_list_like  #30 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def _nil_as(example: T.Any) -> T.Any:  #33 (line in Coconut source)
        """Implementation of nil at the type of example."""  #33 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_mark_as_match  #34 (line in Coconut source)
    def _nil_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """Implementation of nil at the type of example."""  #33 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #33 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
        if TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #33 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #33 (line in Coconut source)
        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #36 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                example = _coconut_sentinel  #36 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #36 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #36 (line in Coconut source)
                    example = _coconut_match_set_name_example  #36 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__nil__")):  #36 (line in Coconut source)
                _coconut_match_check_0 = False  #36 (line in Coconut source)

            if _coconut_match_check_0:  #36 (line in Coconut source)

                    if TYPE_CHECKING:  #36 (line in Coconut source)
                        assert (defines)(example, "__nil__")  #36 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__nil__"))()  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                _coconut_match_temp_1 = False  # type: _coconut.bool  #37 (line in Coconut source)
                _coconut_match_temp_2 = False  # type: _coconut.bool  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_check_0 = False  #37 (line in Coconut source)
                if not _coconut_match_check_0:  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_4 = Just  #37 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, _coconut_match_temp_4)):  #37 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_4, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_4)  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
                    if _coconut_match_check_0:  #37 (line in Coconut source)
                        _coconut_match_check_0 = False  #37 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #37 (line in Coconut source)
                            if _coconut_match_temp_5:  #37 (line in Coconut source)
                                if TYPE_CHECKING:  #37 (line in Coconut source)
                                    _coconut_match_temp_6 = _coconut_match_temp_3  #37 (line in Coconut source)
                                else:  #37 (line in Coconut source)
                                    _coconut_match_temp_6 = _coconut_tuple_getitem(_coconut_match_temp_3, _coconut_all_fields)  #37 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_6) >= 1:  #37 (line in Coconut source)
                                    _coconut_match_temp_7 = (_coconut.len(_coconut_match_temp_6) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_6) <= _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_3, "_coconut_data_defaults", {}) and _coconut_match_temp_6[i] == _coconut.getattr(_coconut_match_temp_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_3, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_3, "__match_args__") else _coconut.len(_coconut_match_temp_6) == 1  #37 (line in Coconut source)
                                    if _coconut_match_temp_7:  #37 (line in Coconut source)
                                        _coconut_match_check_0 = True  #37 (line in Coconut source)

                        if not _coconut_match_check_0:  #37 (line in Coconut source)
                            if not _coconut_match_temp_5:  #37 (line in Coconut source)
                                if TYPE_CHECKING:  #37 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_3, Just)  #37 (line in Coconut source)
                                    _coconut_match_temp_1 = _coconut_self_match(Just, _coconut_match_temp_3)  #37 (line in Coconut source)
                                else:  #37 (line in Coconut source)
                                    _coconut_match_temp_1 = _coconut_self_match(Just, _coconut_match_temp_3)  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                            if _coconut_match_check_0:  #37 (line in Coconut source)
                                _coconut_match_check_0 = False  #37 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #37 (line in Coconut source)
                                    if _coconut_match_temp_1:  #37 (line in Coconut source)
                                        _coconut_match_check_0 = True  #37 (line in Coconut source)

                                if not _coconut_match_check_0:  #37 (line in Coconut source)
                                    if not _coconut_match_temp_1:  #37 (line in Coconut source)
                                        _coconut_match_temp_8 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #37 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_8) is not _coconut.tuple:  #37 (line in Coconut source)
                                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #37 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_8) < 1:  #37 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #37 (line in Coconut source)
                                        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_3, _coconut_match_temp_8[0], _coconut_sentinel)  #37 (line in Coconut source)
                                        if _coconut_match_temp_9 is not _coconut_sentinel:  #37 (line in Coconut source)
                                            _coconut_match_check_0 = True  #37 (line in Coconut source)





                if not _coconut_match_check_0:  #37 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_11 = Nothing  #37 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, _coconut_match_temp_11)):  #37 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
                    if _coconut_match_check_0:  #37 (line in Coconut source)
                        _coconut_match_check_0 = False  #37 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #37 (line in Coconut source)
                            if _coconut_match_temp_12:  #37 (line in Coconut source)
                                _coconut_match_temp_13 = (_coconut_tuple_len(_coconut_match_temp_10) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_10, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_10, i) == _coconut.getattr(_coconut_match_temp_10, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_10, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_10) == 0  #37 (line in Coconut source)
                                if _coconut_match_temp_13:  #37 (line in Coconut source)
                                    _coconut_match_check_0 = True  #37 (line in Coconut source)

                        if not _coconut_match_check_0:  #37 (line in Coconut source)
                            if not _coconut_match_temp_12:  #37 (line in Coconut source)
                                if TYPE_CHECKING:  #37 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_10, Nothing)  #37 (line in Coconut source)
                                    _coconut_match_temp_2 = _coconut_self_match(Nothing, _coconut_match_temp_10)  #37 (line in Coconut source)
                                else:  #37 (line in Coconut source)
                                    _coconut_match_temp_2 = _coconut_self_match(Nothing, _coconut_match_temp_10)  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                            if _coconut_match_check_0:  #37 (line in Coconut source)
                                _coconut_match_check_0 = False  #37 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #37 (line in Coconut source)
                                    if _coconut_match_temp_2:  #37 (line in Coconut source)
                                        _coconut_match_check_0 = True  #37 (line in Coconut source)

                                if not _coconut_match_check_0:  #37 (line in Coconut source)
                                    if not _coconut_match_temp_2:  #37 (line in Coconut source)
                                        _coconut_match_check_0 = True  #37 (line in Coconut source)







            if _coconut_match_check_0:  #37 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #38 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                example = _coconut_sentinel  #38 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #38 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, _Mapping):  #38 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_14  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #38 (line in Coconut source)
                    example = _coconut_match_set_name_example  #38 (line in Coconut source)

            if _coconut_match_check_0:  #38 (line in Coconut source)

                    return _coconut_frozendict()  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #39 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                example = _coconut_sentinel  #39 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #39 (line in Coconut source)
                if (_is_list_like)(_coconut_match_temp_15):  #39 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_15  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #39 (line in Coconut source)
                    example = _coconut_match_set_name_example  #39 (line in Coconut source)

            if _coconut_match_check_0:  #39 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(example, ())  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                example = _coconut_sentinel  #40 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #40 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_16  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #40 (line in Coconut source)
                    example = _coconut_match_set_name_example  #40 (line in Coconut source)

            if _coconut_match_check_0:  #40 (line in Coconut source)

                    raise TypeError("{_coconut_format_0} has no nil (no Align instance)".format(_coconut_format_0=(type(example).__name__)))  #41 (line in Coconut source)



        if _coconut_match_check_0 is False:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nil_as:', _coconut_match_args)  #33 (line in Coconut source)




class Nil(_coconut.collections.namedtuple("Nil", ()), Polymorphic):  #44 (line in Coconut source)
    """
    nil before it knows what Align it's in; resolved using the __nil__
    method (see asTypeOf)
    """  #48 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    @_coconut_tco  #50 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #50 (line in Coconut source)
        return _coconut_tail_call_of(_nil_as)(example)  #51 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #53 (line in Coconut source)
        return self  #53 (line in Coconut source)


    def __repr__(self) -> str:  #55 (line in Coconut source)
        return "nil"  #55 (line in Coconut source)


#: nil :: Align f => f a

nil: T.Any = Nil()  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


__all__ = ["nil", "align", "alignWith", "salign", "padZip", "padZipWith", "lpadZip", "lpadZipWith", "rpadZip", "rpadZipWith", "unalign", "unalignWith"]  #62 (line in Coconut source)
