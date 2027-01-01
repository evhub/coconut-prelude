#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ca5a108

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Clay/Property.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Property (from the clay package): the keys and values of CSS properties,
which can be different for each browser.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from decimal import Decimal  #7 (line in Coconut source)
from decimal import ROUND_FLOOR  #7 (line in Coconut source)
from fractions import Fraction  #8 (line in Coconut source)

from prelude.base.classes import noInstance  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.newtype import Wrapper  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)

#: newtype Number = Number (Fixed E5)
#: -- a number has up to 5 digits after the point
if TYPE_CHECKING:  #17 (line in Coconut source)
    Number = _coconut.TypeAliasType("Number", '_coconut.typing.Union[float, Fraction, Decimal]')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Number = _coconut_type_alias('Number', '_coconut.typing.Union[float, Fraction, Decimal]', _coconut.globals())  #17 (line in Coconut source)



class Prefixed(_coconut.NamedTuple("Prefixed", [("unPrefixed", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]')])):  #20 (line in Coconut source)
    """
    data Prefixed = Prefixed { unPrefixed :: [(Text, Text)] } | Plain { unPlain :: Text }
    -- text that's not the same after each browser's prefix. Text that is (Plain) is a str
    """  #24 (line in Coconut source)

    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('unPrefixed',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        unPrefixed: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPrefixed,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

    @_coconut_tco  #26 (line in Coconut source)
    def __mappend__(self, other: Prefix) -> Prefix:  #26 (line in Coconut source)
        return _coconut_tail_call_of(merge)(self, other)  #26 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPrefixed',))  #26 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    Prefix = _coconut.TypeAliasType("Prefix", '_coconut.typing.Union[str, Prefixed]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Prefix = _coconut_type_alias('Prefix', '_coconut.typing.Union[str, Prefixed]', _coconut.globals())  #29 (line in Coconut source)



if TYPE_CHECKING:  #32 (line in Coconut source)
    def merge(x: Prefix, y: Prefix) -> Prefix:  #32 (line in Coconut source)
        """
    merge :: Prefixed -> Prefixed -> Prefixed
    """  #32 (line in Coconut source)

        if _coconut.isinstance(x, str) and _coconut.isinstance(y, str):  #37 (line in Coconut source)
            _coconut_case_x_0 = x  #37 (line in Coconut source)
            _coconut_case_y_0 = y  #37 (line in Coconut source)
            return _coconut_case_x_0 + _coconut_case_y_0  #37 (line in Coconut source)
        if _coconut.isinstance(x, str) and _coconut.isinstance(y, Prefixed):  #38 (line in Coconut source)
            _coconut_case_x_1 = x  #38 (line in Coconut source)
            _coconut_case_ys_0 = y.unPrefixed  #38 (line in Coconut source)
            return Prefixed(tuple(((p, _coconut_case_x_1 + y) for p, y in _coconut_case_ys_0)))  #38 (line in Coconut source)
        if _coconut.isinstance(x, Prefixed) and _coconut.isinstance(y, str):  #39 (line in Coconut source)
            _coconut_case_xs_0 = x.unPrefixed  #39 (line in Coconut source)
            _coconut_case_y_1 = y  #39 (line in Coconut source)
            return Prefixed(tuple(((p, x + _coconut_case_y_1) for p, x in _coconut_case_xs_0)))  #39 (line in Coconut source)
        if _coconut.isinstance(x,  #41 (line in Coconut source)
            Prefixed) and _coconut.isinstance(y, Prefixed):  #40 (line in Coconut source)
            _coconut_case_xs_1 = x.unPrefixed  #41 (line in Coconut source)
            _coconut_case_ys_1 = y.unPrefixed  #40 (line in Coconut source)
            _coconut_where_after_0 = dict(_coconut_case_ys_1)  #43 (line in Coconut source)


            return Prefixed(tuple(  #40 (line in Coconut source)
                ((p, x + _coconut_where_after_0[p]) for p, x in sorted(_coconut_case_xs_1) if p in _coconut_where_after_0)))  #41 (line in Coconut source)

        raise _coconut.NotImplementedError  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Prefix', "y": 'Prefix', "return": 'Prefix'})  #32 (line in Coconut source)
    def merge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    merge :: Prefixed -> Prefixed -> Prefixed
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #37 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #37 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #37 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1, str):  #37 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)
                y = _coconut_match_set_name_y  #37 (line in Coconut source)

                return x + y  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Prefixed):  #38 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Prefixed and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Prefixed, 'Prefixed', 1)  #38 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_3[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                x = _coconut_match_set_name_x  #38 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #38 (line in Coconut source)

                return Prefixed(tuple(((p, x + y) for p, y in ys)))  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Prefixed):  #39 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Prefixed and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Prefixed, 'Prefixed', 1)  #39 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_6[0]  #39 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_5, str):  #39 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_5  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #39 (line in Coconut source)
                y = _coconut_match_set_name_y  #39 (line in Coconut source)

                return Prefixed(tuple(((p, x + y) for p, x in xs)))  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2:  #40 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #40 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, Prefixed)) and (_coconut.isinstance(_coconut_match_temp_8, Prefixed)):  #40 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Prefixed and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Prefixed, 'Prefixed', 1)  #40 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Prefixed and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Prefixed, 'Prefixed', 1)  #40 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #40 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_9[0]  #40 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_10[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #40 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #40 (line in Coconut source)

                _coconut_where_after_0 = dict(ys)  #43 (line in Coconut source)


                return Prefixed(tuple(  #40 (line in Coconut source)
                    ((p, x + _coconut_where_after_0[p]) for p, x in sorted(xs) if p in _coconut_where_after_0)))  #41 (line in Coconut source)


        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def merge', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




@_coconut_tco  #46 (line in Coconut source)
def plain(x: Prefix) -> str:  #46 (line in Coconut source)
    """
    plain :: Prefixed -> Text
    -- without any browser's prefix
    """  #50 (line in Coconut source)
    if (_coconut.isinstance)(x, str):  #51 (line in Coconut source)
        return x  #51 (line in Coconut source)
    return _coconut_tail_call_of(dict(x.unPrefixed).get)("", "")  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #46 (line in Coconut source)


def quote(s: str) -> str:  #54 (line in Coconut source)
    """
    quote :: Text -> Text
    """  #57 (line in Coconut source)
    return '"' + s.replace('"', '\\"') + '"'  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quote)  #54 (line in Coconut source)


class Value(_coconut.NamedTuple("Value", [("unValue", 'Prefix')])):  #61 (line in Coconut source)
    """
    newtype Value = Value { unValue :: Prefixed }
    -- what a property can be. Each kind of value is a class of its own, so that a type checker
    --  knows which go with which property
    """  #66 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('unValue',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        unValue: Prefix  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unValue,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    def __new__(cls, unValue: Prefix=""):  #61 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unValue,))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #61 (line in Coconut source)
        _field_defaults = {"unValue": __new__.__defaults__[0]}  #61 (line in Coconut source)

    @classmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __mempty__(cls) -> T.Self:  #69 (line in Coconut source)
        return _coconut_tail_call_of(cls)("")  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __mappend__(self, other: Value) -> T.Self:  #71 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(  #71 (line in Coconut source)
            merge(self.unValue, other.unValue))  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unValue',))  #71 (line in Coconut source)

class Literal(_coconut.NamedTuple("Literal", [("literal", 'str')]), Wrapper):  #76 (line in Coconut source)
    """
    newtype Literal = Literal Text
    -- text that's in quotes
    """  #80 (line in Coconut source)

    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('literal',)  #76 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        literal: str  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (literal,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #76 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #76 (line in Coconut source)
        __iter_getitem__ = None  #76 (line in Coconut source)

    def __value__(self) -> Value:  #82 (line in Coconut source)
        return Value(quote(self.literal))  #82 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('literal',))  #82 (line in Coconut source)

def cssNumberText(n: Number) -> str:  #85 (line in Coconut source)
    """
    cssNumberText :: Number -> Text
    """  #88 (line in Coconut source)
    _coconut_where_exact_0 = (  #90 (line in Coconut source)
        Decimal(n.numerator) / Decimal(n.denominator) if (isinstance)(n, Fraction)  #91 (line in Coconut source)
        else Decimal(str(n)))  #92 (line in Coconut source)
    _coconut_where_fixed_0 = _coconut_where_exact_0.quantize(Decimal("0.00001"), ROUND_FLOOR)  #94 (line in Coconut source)


    return "0" if _coconut_where_fixed_0 == 0 else f"{_coconut_where_fixed_0.normalize():f}"  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cssNumberText)  #85 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def value(x: T.Any) -> Value:  #97 (line in Coconut source)
        """
    value :: Val a => a -> Value
    -- the __value__ method. Text is as it is, a list has commas in between, and a tuple has spaces
    """  #97 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut.isinstance(x, Value):  #103 (line in Coconut source)
            _coconut_case_x_2 = x  #103 (line in Coconut source)
            return _coconut_case_x_2  #103 (line in Coconut source)
        _coconut_case_x_3 = x  #104 (line in Coconut source)
        if (defines)(_coconut_case_x_3, "__value__"):  #104 (line in Coconut source)
            return method(_coconut_case_x_3, "__value__")()  #104 (line in Coconut source)
        if _coconut.isinstance(x, str):  #105 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #105 (line in Coconut source)
            return Value(_coconut_case_x_4)  #105 (line in Coconut source)
        _coconut_case_item_0 = x  #106 (line in Coconut source)
        if _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #106 (line in Coconut source)
            return Value(cssNumberText(_coconut_case_x_5))  #106 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if (x is None or _coconut.is_instance(x, _coconut_case_instance_0)):  #107 (line in Coconut source)
            return Value("")  #107 (line in Coconut source)
        if (_coconut.isinstance(x, Just) or _coconut.isinstance(x, Left) or _coconut.isinstance(x, Right)):  #108 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #108 (line in Coconut source)
            return value(_coconut_case_x_6)  #108 (line in Coconut source)
        if _coconut.isinstance(x, list):  #109 (line in Coconut source)
            _coconut_case_xs_2 = x  #109 (line in Coconut source)
            return _between(",", _coconut_case_xs_2)  #109 (line in Coconut source)
        _coconut_case_xs_3 = x  #110 (line in Coconut source)
        if type(_coconut_case_xs_3) is tuple:  #110 (line in Coconut source)
            return noCommas(_coconut_case_xs_3)  #110 (line in Coconut source)
        return noInstance("Val", x)  #111 (line in Coconut source)


else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #97 (line in Coconut source)
    def value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    value :: Val a => a -> Value
    -- the __value__ method. Text is as it is, a list has commas in between, and a tuple has spaces
    """  #97 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #97 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #97 (line in Coconut source)
        while True:  #97 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
            if not _coconut_match_check_1:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_11, Value):  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)
                    x = _coconut_match_set_name_x  #103 (line in Coconut source)

                    return x  #103 (line in Coconut source)

            if not _coconut_match_check_1:  #104 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #104 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_1 = True  #104 (line in Coconut source)
                if _coconut_match_check_1:  #104 (line in Coconut source)
                    x = _coconut_match_set_name_x  #104 (line in Coconut source)
                    if (defines)(x, "__value__"):  #104 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__value__"))()  #104 (line in Coconut source)
                    else:  #104 (line in Coconut source)
                        _coconut_match_check_1 = False  #104 (line in Coconut source)

            if not _coconut_match_check_1:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_13, str):  #105 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
                if _coconut_match_check_1:  #105 (line in Coconut source)
                    x = _coconut_match_set_name_x  #105 (line in Coconut source)

                    return Value(x)  #105 (line in Coconut source)

            if not _coconut_match_check_1:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, (int, float, Fraction, Decimal)):  #106 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
                if _coconut_match_check_1:  #106 (line in Coconut source)
                    x = _coconut_match_set_name_x  #106 (line in Coconut source)

                    return Value(cssNumberText(x))  #106 (line in Coconut source)

            if not _coconut_match_check_1:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_1 = True  #107 (line in Coconut source)
                if _coconut_match_check_1:  #107 (line in Coconut source)
                    _coconut_match_check_1 = False  #107 (line in Coconut source)
                    if not _coconut_match_check_1:  #107 (line in Coconut source)
                        if _coconut_match_temp_15 is None:  #107 (line in Coconut source)
                            _coconut_match_check_1 = True  #107 (line in Coconut source)

                    if not _coconut_match_check_1:  #107 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #107 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #107 (line in Coconut source)
                                _coconut_match_check_1 = True  #107 (line in Coconut source)

                if _coconut_match_check_1:  #107 (line in Coconut source)

                    return Value("")  #107 (line in Coconut source)

            if not _coconut_match_check_1:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
                if _coconut_match_check_1:  #108 (line in Coconut source)
                    _coconut_match_check_1 = False  #108 (line in Coconut source)
                    if not _coconut_match_check_1:  #108 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #108 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #108 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_18[0]  #108 (line in Coconut source)
                                _coconut_match_check_1 = True  #108 (line in Coconut source)
                        if _coconut_match_check_1:  #108 (line in Coconut source)
                            x = _coconut_match_set_name_x  #108 (line in Coconut source)

                    if not _coconut_match_check_1:  #108 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17  #108 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_19, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #108 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #108 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_20[0]  #108 (line in Coconut source)
                                _coconut_match_check_1 = True  #108 (line in Coconut source)
                        if _coconut_match_check_1:  #108 (line in Coconut source)
                            x = _coconut_match_set_name_x  #108 (line in Coconut source)

                    if not _coconut_match_check_1:  #108 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_17  #108 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #108 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #108 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_22[0]  #108 (line in Coconut source)
                                _coconut_match_check_1 = True  #108 (line in Coconut source)
                        if _coconut_match_check_1:  #108 (line in Coconut source)
                            x = _coconut_match_set_name_x  #108 (line in Coconut source)

                if _coconut_match_check_1:  #108 (line in Coconut source)

                    try:  #108 (line in Coconut source)
                        _coconut_tre_check_0 = value is _coconut_recursive_func_0  #108 (line in Coconut source)
                    except _coconut.NameError:  #108 (line in Coconut source)
                        _coconut_tre_check_0 = False  #108 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #108 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #108 (line in Coconut source)
                        continue  #108 (line in Coconut source)
                    else:  #108 (line in Coconut source)
                        return _coconut_tail_call_of(value)(x)  #108 (line in Coconut source)


            if not _coconut_match_check_1:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #109 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_23, list):  #109 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_23  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_1 = True  #109 (line in Coconut source)
                if _coconut_match_check_1:  #109 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #109 (line in Coconut source)

                    return _coconut_tail_call_of(_between)(",", xs)  #109 (line in Coconut source)

            if not _coconut_match_check_1:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #110 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_24  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_1 = True  #110 (line in Coconut source)
                if _coconut_match_check_1:  #110 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #110 (line in Coconut source)
                    if type(xs) is tuple:  #110 (line in Coconut source)

                        return _coconut_tail_call_of(noCommas)(xs)  #110 (line in Coconut source)
                    else:  #110 (line in Coconut source)
                        _coconut_match_check_1 = False  #110 (line in Coconut source)

            if not _coconut_match_check_1:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_1 = True  #111 (line in Coconut source)
                if _coconut_match_check_1:  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Val", x)  #111 (line in Coconut source)



            if _coconut_match_check_1 is False:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def value', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            return None  #97 (line in Coconut source)

    _coconut_recursive_func_0 = value  #97 (line in Coconut source)



def _between(sep: str, xs: _coconut.typing.Iterable[T.Any]) -> Value:  #114 (line in Coconut source)
    values = [value(x).unValue for x in xs]  #115 (line in Coconut source)
    return Value(  #116 (line in Coconut source)
        reduce(lambda a, b: merge(merge(a, sep), b), values[1:], values[0])  #117 (line in Coconut source)
        if values  #118 (line in Coconut source)
        else "")  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #114 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def noCommas(xs: _coconut.typing.Iterable[T.Any]) -> Value:  #123 (line in Coconut source)
    """
    noCommas :: Val a => [a] -> Value
    -- with spaces in between (Haskell's a ! b ! c too, which is (a, b, c) here)
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_between)(" ", xs)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noCommas)  #123 (line in Coconut source)


def _call(name: str, *args: T.Any) -> Value:  #131 (line in Coconut source)
    """
    call :: Text -> [Value] -> Value
    -- a function in CSS: _call("scale", 1, 2) is scale(1,2)
    """  #135 (line in Coconut source)
    return Value(merge(merge(name + "(", _between(",", args).unValue), ")"))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #131 (line in Coconut source)


__all__ = [  #139 (line in Coconut source)
    "Number",  #140 (line in Coconut source)
    "Prefixed",  #141 (line in Coconut source)
    "Prefix",  #142 (line in Coconut source)
    "merge",  #143 (line in Coconut source)
    "plain",  #144 (line in Coconut source)
    "quote",  #145 (line in Coconut source)
    "Value",  #146 (line in Coconut source)
    "Literal",  #147 (line in Coconut source)
    "cssNumberText",  #148 (line in Coconut source)
    "value",  #149 (line in Coconut source)
    "noCommas"]  #150 (line in Coconut source)
