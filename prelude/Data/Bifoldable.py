#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c959365

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/Bifoldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bifoldable: folds over both arguments of a Bifunctor (Either,
pairs, Const, or any type with a __bitoList__ method returning an
iterable of Left and Right items).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Ordering  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #11 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.base.foldable import foldr1  #13 (line in Coconut source)
from prelude.base.foldable import foldl1  #13 (line in Coconut source)
from prelude.base.foldable import foldrM  #13 (line in Coconut source)
from prelude.base.foldable import foldlM  #13 (line in Coconut source)
from prelude.base.foldable import traverse_  #13 (line in Coconut source)
from prelude.base.foldable import asum  #13 (line in Coconut source)
from prelude.base.foldable import maximum  #13 (line in Coconut source)
from prelude.base.foldable import minimum  #13 (line in Coconut source)
from prelude.base.foldable import maximumBy  #13 (line in Coconut source)
from prelude.base.foldable import minimumBy  #13 (line in Coconut source)
from prelude.base.foldable import concat  #13 (line in Coconut source)
from prelude.base.foldable import find  #13 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    def _bitoList(x: T.Any) -> T.List[T.Any]:  #29 (line in Coconut source)
        """The contents of x, as Left(a)s and Right(b)s."""  #29 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
        _coconut_case_x_0 = x  #32 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__bitoList__"):  #32 (line in Coconut source)
            return list(method(_coconut_case_x_0, "__bitoList__")())  #32 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #33 (line in Coconut source)
            a = _coconut_sentinel  #33 (line in Coconut source)
            return [Left(a),]  #33 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #34 (line in Coconut source)
            b = _coconut_sentinel  #34 (line in Coconut source)
            return [Right(b),]  #34 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #35 (line in Coconut source)
        _coconut_case_item_0 = x  #35 (line in Coconut source)
        if _coconut.bool():  #35 (line in Coconut source)
            _coconut_case_x_1 = p = q = _coconut_sentinel  #35 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #35 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 2  #35 (line in Coconut source)
            if _is_plain_tuple(_coconut_case_x_1):  #35 (line in Coconut source)
                return [Left(p), Right(q)]  #35 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #36 (line in Coconut source)
        raise TypeError(f"{type(_coconut_case_x_2).__name__} is not Bifoldable")  #37 (line in Coconut source)


else:  #29 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[T.Any]'})  #29 (line in Coconut source)
    def _bitoList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """The contents of x, as Left(a)s and Right(b)s."""  #29 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #29 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)
                if not TYPE_CHECKING:  #32 (line in Coconut source)
                    x, = _coconut_match_iterators_0.give_all(x)  #32 (line in Coconut source)
                if (defines)(x, "__bitoList__"):  #32 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #32 (line in Coconut source)
                        x, = _coconut_match_iterators_0.finish((0,), x)  #32 (line in Coconut source)

                    return list(method(x, "__bitoList__")())  #32 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut_match_check_0 = False  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 1:  #33 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #33 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #33 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #33 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_2[0]  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_0 = True  #33 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #33 (line in Coconut source)
                        _coconut_match_check_0 = None  #33 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Left, 'Left', 1, ())  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                a = _coconut_match_set_name_a  #33 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #33 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #33 (line in Coconut source)

                return [Left(a),]  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 1:  #34 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #34 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #34 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #34 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[0]  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #34 (line in Coconut source)
                        _coconut_match_check_0 = None  #34 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Right, 'Right', 1, ())  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                b = _coconut_match_set_name_b  #34 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #34 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #34 (line in Coconut source)

                return [Right(b),]  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_5) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0)):  #35 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #35 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_5), _coconut_match_temp_5)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_5) is not _coconut.list else _coconut_match_temp_5  #35 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_6) >= 2:  #35 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_6[-2]  #35 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_6[-1]  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)
                p = _coconut_match_set_name_p  #35 (line in Coconut source)
                q = _coconut_match_set_name_q  #35 (line in Coconut source)
                if not TYPE_CHECKING:  #35 (line in Coconut source)
                    x, = _coconut_match_iterators_0.give_all(x)  #35 (line in Coconut source)
                if _is_plain_tuple(x):  #35 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #35 (line in Coconut source)
                        x, = _coconut_match_iterators_0.finish((0,), x)  #35 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types))):  #35 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((*_, p, q) as x if _is_plain_tuple(x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)

                    return [Left(p), Right(q)]  #35 (line in Coconut source)
                else:  #35 (line in Coconut source)
                    _coconut_match_check_0 = False  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #36 (line in Coconut source)
                    x, = _coconut_match_iterators_0.finish((0,), x)  #36 (line in Coconut source)

                raise TypeError(f"{type(x).__name__} is not Bifoldable")  #37 (line in Coconut source)



        if not _coconut_match_check_0:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bitoList', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #29 (line in Coconut source)




@_coconut_tco  #40 (line in Coconut source)
def _either(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], e: T.Any) -> T.Any:  #40 (line in Coconut source)
    if (isinstance)(e, Left):  #41 (line in Coconut source)
        return _coconut_tail_call_of(f)(e.x)  #41 (line in Coconut source)
    return _coconut_tail_call_of(g)(e.x)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either)  #40 (line in Coconut source)


def bifoldMap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #44 (line in Coconut source)
    """
    bifoldMap :: Monoid m => (a -> m) -> (b -> m) -> p a b -> m
    """  #47 (line in Coconut source)
    return (  #48 (line in Coconut source)
        (reduce)(mappend,  #51 (line in Coconut source)
        (map)(_coconut_partial(_either, f, g),  #50 (line in Coconut source)
        _bitoList(x))  #49 (line in Coconut source)
        , mempty))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldMap)  #44 (line in Coconut source)


def bifoldr(  #55 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #56 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #57 (line in Coconut source)
    init: T.Any,  #58 (line in Coconut source)
    x: T.Any  #59 (line in Coconut source)
    ) -> T.Any:  #60 (line in Coconut source)
    """
    bifoldr :: (a -> c -> c) -> (b -> c -> c) -> c -> p a b -> c
    """  #63 (line in Coconut source)
    return reduce(  #64 (line in Coconut source)
        lambda acc, e: (f if (isinstance)(e, Left) else g)(e.x, acc),  #65 (line in Coconut source)
        reversed(_bitoList(x)),  #66 (line in Coconut source)
        init)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldr)  #55 (line in Coconut source)


def bifoldl(  #71 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #72 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #73 (line in Coconut source)
    init: T.Any,  #74 (line in Coconut source)
    x: T.Any  #75 (line in Coconut source)
    ) -> T.Any:  #76 (line in Coconut source)
    """
    bifoldl :: (c -> a -> c) -> (c -> b -> c) -> c -> p a b -> c
    """  #79 (line in Coconut source)
    return reduce(lambda acc, e: (f if (isinstance)(e, Left) else g)(acc, e.x), _bitoList(x), init)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldl)  #71 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def bifold(x: T.Any) -> T.Any:  #83 (line in Coconut source)
    """
    bifold :: (Bifoldable p, Monoid m) => p m m -> m
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(bifoldMap)(ident, ident, x)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifold)  #83 (line in Coconut source)


bifoldr_ = bifoldr  #90 (line in Coconut source)
bifoldl_ = bifoldl  #91 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def bifoldr1(f: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0], x: T.Any) -> _coconut_typevar_A_0:  #94 (line in Coconut source)
    """
    bifoldr1 :: Bifoldable t => (a -> a -> a) -> t a a -> a
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(foldr1)(f, biList(x))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldr1)  #94 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def bifoldl1(f: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_A_1], _coconut_typevar_A_1], x: T.Any) -> _coconut_typevar_A_1:  #101 (line in Coconut source)
    """
    bifoldl1 :: Bifoldable t => (a -> a -> a) -> t a a -> a
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(foldl1)(f, biList(x))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldl1)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def bifoldrM(  #108 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #109 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #110 (line in Coconut source)
    init: T.Any,  #111 (line in Coconut source)
    x: T.Any  #112 (line in Coconut source)
    ) -> T.Any:  #113 (line in Coconut source)
    """
    bifoldrM :: (Bifoldable t, Monad m) => (a -> c -> m c) -> (b -> c -> m c) -> c -> t a b -> m c
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(foldrM)(lambda e, acc: (f if (isinstance)(e, Left) else g)(e.x, acc), init, _bitoList(x))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldrM)  #108 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def bifoldlM(  #120 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #121 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #122 (line in Coconut source)
    init: T.Any,  #123 (line in Coconut source)
    x: T.Any  #124 (line in Coconut source)
    ) -> T.Any:  #125 (line in Coconut source)
    """
    bifoldlM :: (Bifoldable t, Monad m) => (a -> b -> m a) -> (a -> c -> m a) -> a -> t b c -> m a
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(foldlM)(lambda acc, e: (f if (isinstance)(e, Left) else g)(acc, e.x), init, _bitoList(x))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldlM)  #120 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def bitraverse_(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #132 (line in Coconut source)
    """
    bitraverse_ :: (Bifoldable t, Applicative f) => (a -> f c) -> (b -> f d) -> t a b -> f ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(_coconut_partial(_either, f, g), _bitoList(x))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitraverse_)  #132 (line in Coconut source)


bimapM_ = bitraverse_  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def bifor_(x: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #142 (line in Coconut source)
    """
    bifor_ :: (Bifoldable t, Applicative f) => t a b -> (a -> f c) -> (b -> f d) -> f ()
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse_)(f, g, x)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifor_)  #142 (line in Coconut source)


biforM_ = bifor_  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def bisequence_(x: T.Any) -> T.Any:  #152 (line in Coconut source)
    """
    bisequence_ :: (Bifoldable t, Applicative f) => t (f a) (f b) -> f ()
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse_)(ident, ident, x)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisequence_)  #152 (line in Coconut source)


bisequenceA_ = bisequence_  #159 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def biasum(x: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    biasum :: (Bifoldable t, Alternative f) => t (f a) (f a) -> f a
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(asum)(biList(x))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biasum)  #162 (line in Coconut source)


bimsum = biasum  #169 (line in Coconut source)


def biList(x: T.Any) -> T.List[T.Any]:  #172 (line in Coconut source)
    """
    biList :: Bifoldable t => t a a -> [a]
    """  #175 (line in Coconut source)
    return [e.x for e in _bitoList(x)]  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biList)  #172 (line in Coconut source)


def bilength(x: T.Any) -> int:  #179 (line in Coconut source)
    """
    bilength :: Bifoldable t => t a b -> Int
    """  #182 (line in Coconut source)
    return len(_bitoList(x))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bilength)  #179 (line in Coconut source)


def binull(x: T.Any) -> bool:  #186 (line in Coconut source)
    """
    binull :: Bifoldable t => t a b -> Bool
    """  #189 (line in Coconut source)
    return not _bitoList(x)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binull)  #186 (line in Coconut source)


def biany(f: _coconut.typing.Callable[[T.Any], bool], g: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> bool:  #193 (line in Coconut source)
    """
    biany :: Bifoldable t => (a -> Bool) -> (b -> Bool) -> t a b -> Bool
    """  #196 (line in Coconut source)
    return any((_either(f, g, e) for e in _bitoList(x)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biany)  #193 (line in Coconut source)


def biall(f: _coconut.typing.Callable[[T.Any], bool], g: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> bool:  #200 (line in Coconut source)
    """
    biall :: Bifoldable t => (a -> Bool) -> (b -> Bool) -> t a b -> Bool
    """  #203 (line in Coconut source)
    return all((_either(f, g, e) for e in _bitoList(x)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biall)  #200 (line in Coconut source)


def bielem(y: T.Any, x: T.Any) -> bool:  #207 (line in Coconut source)
    """
    bielem :: (Bifoldable t, Eq a) => a -> t a a -> Bool
    """  #210 (line in Coconut source)
    return y in biList(x)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bielem)  #207 (line in Coconut source)


def bisum(x: T.Any) -> T.Any:  #214 (line in Coconut source)
    """
    bisum :: (Bifoldable t, Num a) => t a a -> a
    """  #217 (line in Coconut source)
    return sum(biList(x))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisum)  #214 (line in Coconut source)


def biproduct(x: T.Any) -> T.Any:  #221 (line in Coconut source)
    """
    biproduct :: (Bifoldable t, Num a) => t a a -> a
    """  #224 (line in Coconut source)
    return reduce((_coconut.operator.mul), biList(x), 1)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biproduct)  #221 (line in Coconut source)


def binotElem(y: T.Any, x: T.Any) -> bool:  #228 (line in Coconut source)
    """
    binotElem :: (Bifoldable t, Eq a) => a -> t a a -> Bool
    """  #231 (line in Coconut source)
    return not bielem(y, x)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binotElem)  #228 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def biconcat(x: T.Any) -> T.Any:  #235 (line in Coconut source)
    """
    biconcat :: Bifoldable t => t [a] [a] -> [a]
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(concat)(biList(x))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biconcat)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def biconcatMap(f: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], g: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any) -> T.Any:  #242 (line in Coconut source)
    """
    biconcatMap :: Bifoldable t => (a -> [c]) -> (b -> [c]) -> t a b -> [c]
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(concat)([_either(f, g, e) for e in _bitoList(x)])  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biconcatMap)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def bimaximum(x: T.Any) -> T.Any:  #249 (line in Coconut source)
    """
    bimaximum :: (Bifoldable t, Ord a) => t a a -> a
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(maximum)(biList(x))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimaximum)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def biminimum(x: T.Any) -> T.Any:  #256 (line in Coconut source)
    """
    biminimum :: (Bifoldable t, Ord a) => t a a -> a
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(minimum)(biList(x))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biminimum)  #256 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def bimaximumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], Ordering], x: T.Any) -> _coconut_typevar_A_2:  #263 (line in Coconut source)
    """
    bimaximumBy :: Bifoldable t => (a -> a -> Ordering) -> t a a -> a
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(maximumBy)(cmp, biList(x))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimaximumBy)  #263 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def biminimumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_A_3], Ordering], x: T.Any) -> _coconut_typevar_A_3:  #270 (line in Coconut source)
    """
    biminimumBy :: Bifoldable t => (a -> a -> Ordering) -> t a a -> a
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(minimumBy)(cmp, biList(x))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biminimumBy)  #270 (line in Coconut source)


def biand(x: T.Any) -> bool:  #277 (line in Coconut source)
    """
    biand :: Bifoldable t => t Bool Bool -> Bool
    """  #280 (line in Coconut source)
    return all(biList(x))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biand)  #277 (line in Coconut source)


def bior(x: T.Any) -> bool:  #284 (line in Coconut source)
    """
    bior :: Bifoldable t => t Bool Bool -> Bool
    """  #287 (line in Coconut source)
    return any(biList(x))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bior)  #284 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def bifind(pred: _coconut.typing.Callable[[_coconut_typevar_A_4], bool], x: T.Any) -> Maybe[_coconut_typevar_A_4]:  #291 (line in Coconut source)
    """
    bifind :: Bifoldable t => (a -> Bool) -> t a a -> Maybe a
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(find)(pred, biList(x))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifind)  #291 (line in Coconut source)


__all__ = [  #298 (line in Coconut source)
    "bifoldMap",  #299 (line in Coconut source)
    "bifoldr",  #300 (line in Coconut source)
    "bifoldl",  #301 (line in Coconut source)
    "biList",  #302 (line in Coconut source)
    "bilength",  #303 (line in Coconut source)
    "binull",  #304 (line in Coconut source)
    "biany",  #305 (line in Coconut source)
    "biall",  #306 (line in Coconut source)
    "bielem",  #307 (line in Coconut source)
    "bisum",  #308 (line in Coconut source)
    "biproduct",  #309 (line in Coconut source)
    "bifold",  #310 (line in Coconut source)
    "bifoldr_",  #311 (line in Coconut source)
    "bifoldl_",  #312 (line in Coconut source)
    "bifoldr1",  #313 (line in Coconut source)
    "bifoldl1",  #314 (line in Coconut source)
    "bifoldrM",  #315 (line in Coconut source)
    "bifoldlM",  #316 (line in Coconut source)
    "bitraverse_",  #317 (line in Coconut source)
    "bimapM_",  #318 (line in Coconut source)
    "bifor_",  #319 (line in Coconut source)
    "biforM_",  #320 (line in Coconut source)
    "bisequence_",  #321 (line in Coconut source)
    "bisequenceA_",  #322 (line in Coconut source)
    "biasum",  #323 (line in Coconut source)
    "bimsum",  #324 (line in Coconut source)
    "binotElem",  #325 (line in Coconut source)
    "biconcat",  #326 (line in Coconut source)
    "biconcatMap",  #327 (line in Coconut source)
    "bimaximum",  #328 (line in Coconut source)
    "biminimum",  #329 (line in Coconut source)
    "bimaximumBy",  #330 (line in Coconut source)
    "biminimumBy",  #331 (line in Coconut source)
    "biand",  #332 (line in Coconut source)
    "bior",  #333 (line in Coconut source)
    "bifind"]  #334 (line in Coconut source)
