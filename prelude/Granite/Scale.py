#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5ec0af94

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Granite/Scale.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Scale: from data to places between 0 and 1, and the ticks at an axis.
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



import math  #5 (line in Coconut source)

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.Granite.Format import Formatter  #8 (line in Coconut source)
from prelude.Granite.Format import runFormatter  #8 (line in Coconut source)
from prelude.Granite.Internal.Util import eps  #9 (line in Coconut source)
from prelude.Granite.Spec import Base2  #10 (line in Coconut source)
from prelude.Granite.Spec import Base10  #10 (line in Coconut source)
from prelude.Granite.Spec import BaseE  #10 (line in Coconut source)
from prelude.Granite.Spec import BreaksAt  #10 (line in Coconut source)
from prelude.Granite.Spec import BreaksCount  #10 (line in Coconut source)
from prelude.Granite.Spec import BreaksNice  #10 (line in Coconut source)
from prelude.Granite.Spec import BreaksSpec  #10 (line in Coconut source)
from prelude.Granite.Spec import Expand  #10 (line in Coconut source)
from prelude.Granite.Spec import LogBase  #10 (line in Coconut source)
from prelude.Granite.Spec import Scale  #10 (line in Coconut source)
from prelude.Granite.Spec import ScaleOpts  #10 (line in Coconut source)
from prelude.Granite.Spec import SIdentity  #10 (line in Coconut source)
from prelude.Granite.Spec import SLinear  #10 (line in Coconut source)
from prelude.Granite.Spec import SLog  #10 (line in Coconut source)
from prelude.Granite.Spec import SReverse  #10 (line in Coconut source)
from prelude.Granite.Spec import SSqrt  #10 (line in Coconut source)
from prelude.Granite.Spec import defScaleOpts  #10 (line in Coconut source)


class TrainedScale(_coconut.NamedTuple("TrainedScale", [("tsDomain", '(_coconut.typing.Tuple[float, float])'), ("tsProject", '_coconut.typing.Callable[[float], float]'), ("tsUnproject", '_coconut.typing.Callable[[float], float]'), ("tsBreaks", '_coconut.typing.Sequence[float]'), ("tsLabels", '_coconut.typing.Sequence[str]')])):  #31 (line in Coconut source)
    """
    data TrainedScale = TrainedScale
      { tsDomain :: (Double, Double), tsProject, tsUnproject :: Double -> Double, tsBreaks :: [Double], tsLabels :: [Text] }
    """  #41 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('tsDomain', 'tsProject', 'tsUnproject', 'tsBreaks', 'tsLabels')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        tsDomain: (_coconut.typing.Tuple[float, float])  #31 (line in Coconut source)
        tsProject: _coconut.typing.Callable[[float], float]  #31 (line in Coconut source)
        tsUnproject: _coconut.typing.Callable[[float], float]  #31 (line in Coconut source)
        tsBreaks: _coconut.typing.Sequence[float]  #31 (line in Coconut source)
        tsLabels: _coconut.typing.Sequence[str]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsDomain, tsProject, tsUnproject, tsBreaks, tsLabels,) = _coconut.data_field_getters(5)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsDomain', 'tsProject', 'tsUnproject', 'tsBreaks', 'tsLabels'))  #31 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def train(scale: Scale, found: (_coconut.typing.Tuple[float, float])) -> TrainedScale:  #44 (line in Coconut source)
        """
    train :: Scale -> (Double, Double) -> TrainedScale
    -- a scale for data between two values
    """  #44 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SLinear, 'SLinear', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SLog, 'SLog', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SSqrt, 'SSqrt', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SIdentity, 'SIdentity', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SReverse, 'SReverse', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut.isinstance(scale, SLinear):  #50 (line in Coconut source)
            _coconut_case_opts_0 = _coconut.data_fields_tuple(_coconut.fields_of(SLinear)(scale))[0]  #50 (line in Coconut source)
            return _linear(_coconut_case_opts_0, found)  #50 (line in Coconut source)
        if _coconut.isinstance(scale, SLog):  #51 (line in Coconut source)
            base = _coconut.data_fields_tuple(_coconut.fields_of(SLog)(scale))[0]  #51 (line in Coconut source)
            _coconut_case_opts_1 = _coconut.data_fields_tuple(_coconut.fields_of(SLog)(scale))[1]  #51 (line in Coconut source)
            return _log(_base(base), _coconut_case_opts_1, found)  #51 (line in Coconut source)
        if _coconut.isinstance(scale, SSqrt):  #52 (line in Coconut source)
            _coconut_case_opts_2 = _coconut.data_fields_tuple(_coconut.fields_of(SSqrt)(scale))[0]  #52 (line in Coconut source)
            return _sqrt(_coconut_case_opts_2, found)  #52 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SIdentity, _coconut.typing.cast(SIdentity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(scale, _coconut_case_instance_0):  #53 (line in Coconut source)
            return _trained(  #54 (line in Coconut source)
                found,  #55 (line in Coconut source)
                ident,  #56 (line in Coconut source)
                ident,  #57 (line in Coconut source)
                chooseBreaks(BreaksNice(), found),  #58 (line in Coconut source)
                defScaleOpts.scaleLabels)  #59 (line in Coconut source)
        if _coconut.isinstance(scale, SReverse):  #61 (line in Coconut source)
            inner = _coconut.data_fields_tuple(_coconut.fields_of(SReverse)(scale))[0]  #61 (line in Coconut source)
            _coconut_where_trained_0 = train(inner, found)  #66 (line in Coconut source)
            return _coconut_where_trained_0._replace(  #62 (line in Coconut source)
                tsProject=lambda v: 1 - _coconut_where_trained_0.tsProject(v),  #63 (line in Coconut source)
                tsUnproject=lambda t: _coconut_where_trained_0.tsUnproject(1 - t))  #64 (line in Coconut source)

        return _linear(defScaleOpts, found)  #67 (line in Coconut source)


else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('1 scale, found', {"scale": 'Scale', "found": '(_coconut.typing.Tuple[float, float])', "return": 'TrainedScale'})  #44 (line in Coconut source)
    def train(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    train :: Scale -> (Double, Double) -> TrainedScale
    -- a scale for data between two values
    """  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SLinear if TYPE_CHECKING or _coconut_type(SLinear) is _coconut_type else _coconut_checkable(SLinear)):  #50 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, SLinear, 'SLinear', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_1  #50 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_2[0]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #50 (line in Coconut source)
                        _coconut_match_check_0 = None  #50 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, SLinear, 'SLinear', 1, ())  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #50 (line in Coconut source)
                found = _coconut_match_set_name_found  #50 (line in Coconut source)

                return _coconut_tail_call_of(_linear)(opts, found)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #51 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, SLog if TYPE_CHECKING or _coconut_type(SLog) is _coconut_type else _coconut_checkable(SLog)):  #51 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, SLog, 'SLog', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_4  #51 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_base = _coconut_match_temp_5[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_5[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #51 (line in Coconut source)
                        _coconut_match_check_0 = None  #51 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, SLog, 'SLog', 2, ())  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                base = _coconut_match_set_name_base  #51 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #51 (line in Coconut source)
                found = _coconut_match_set_name_found  #51 (line in Coconut source)

                return _coconut_tail_call_of(_log)(_base(base), opts, found)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SSqrt if TYPE_CHECKING or _coconut_type(SSqrt) is _coconut_type else _coconut_checkable(SSqrt)):  #52 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, SSqrt, 'SSqrt', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_7  #52 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_8[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, SSqrt, 'SSqrt', 1, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #52 (line in Coconut source)
                found = _coconut_match_set_name_found  #52 (line in Coconut source)

                return _coconut_tail_call_of(_sqrt)(opts, found)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SIdentity if TYPE_CHECKING or _coconut_type(SIdentity) is _coconut_type else _coconut_checkable(SIdentity)):  #53 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, SIdentity, 'SIdentity', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_10  #53 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #53 (line in Coconut source)
                        _coconut_match_check_0 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, SIdentity, 'SIdentity', 0, ())  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                found = _coconut_match_set_name_found  #53 (line in Coconut source)

                return _coconut_tail_call_of(_trained)(  #54 (line in Coconut source)
                    found,  #55 (line in Coconut source)
                    ident,  #56 (line in Coconut source)
                    ident,  #57 (line in Coconut source)
                    chooseBreaks(BreaksNice(), found),  #58 (line in Coconut source)
                    defScaleOpts.scaleLabels)  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, SReverse if TYPE_CHECKING or _coconut_type(SReverse) is _coconut_type else _coconut_checkable(SReverse)):  #61 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, SReverse, 'SReverse', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_13  #61 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_14[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #61 (line in Coconut source)
                        _coconut_match_check_0 = None  #61 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, SReverse, 'SReverse', 1, ())  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #61 (line in Coconut source)
                found = _coconut_match_set_name_found  #61 (line in Coconut source)

                _coconut_where_trained_0 = train(inner, found)  #66 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_trained_0._replace)(  #62 (line in Coconut source)
                    tsProject=lambda v: 1 - _coconut_where_trained_0.tsProject(v),  #63 (line in Coconut source)
                    tsUnproject=lambda t: _coconut_where_trained_0.tsUnproject(1 - t))  #64 (line in Coconut source)


        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #67 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_15  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                found = _coconut_match_set_name_found  #67 (line in Coconut source)

                return _coconut_tail_call_of(_linear)(defScaleOpts, found)  #67 (line in Coconut source)



        if not _coconut_match_check_0:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def train', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #44 (line in Coconut source)




def _trained(  #70 (line in Coconut source)
    domain: (_coconut.typing.Tuple[float, float]),  #71 (line in Coconut source)
    project: _coconut.typing.Callable[[float], float],  #72 (line in Coconut source)
    unproject: _coconut.typing.Callable[[float], float],  #73 (line in Coconut source)
    breaks: _coconut.typing.Sequence[float],  #74 (line in Coconut source)
    labels: Formatter  #75 (line in Coconut source)
    ) -> TrainedScale:  #76 (line in Coconut source)
    return TrainedScale(  #77 (line in Coconut source)
        domain,  #78 (line in Coconut source)
        project,  #79 (line in Coconut source)
        unproject,  #80 (line in Coconut source)
        breaks,  #81 (line in Coconut source)
        (tuple)((_coconut.map)(_coconut_partial(runFormatter, labels), breaks)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trained)  #70 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _linear(opts: ScaleOpts, found: (_coconut.typing.Tuple[float, float])) -> TrainedScale:  #86 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = _expanded(opts.scaleExpand, _overridden(opts.scaleDomain, found))  #94 (line in Coconut source)
    _coconut_where_length_0 = _coconut_where_high_0 - _coconut_where_low_0 + eps  #95 (line in Coconut source)


    return _coconut_tail_call_of(_trained)((_coconut_where_low_0, _coconut_where_high_0),  #87 (line in Coconut source)
        lambda v: (v - _coconut_where_low_0) /  #89 (line in Coconut source)
        _coconut_where_length_0, lambda t: _coconut_where_low_0 + t * _coconut_where_length_0,  #90 (line in Coconut source)
        chooseBreaks(opts.scaleBreaks, (_coconut_where_low_0, _coconut_where_high_0)),  #91 (line in Coconut source)
        opts.scaleLabels)  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linear)  #86 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _log(b: float, opts: ScaleOpts, found: (_coconut.typing.Tuple[float, float])) -> TrainedScale:  #98 (line in Coconut source)
    _coconut_where_least_0 = found[0] if found[0] > 0 else found[1] / 1000 if found[1] > 0 else 1  #106 (line in Coconut source)
    _coconut_where_most_0 = found[1] if found[1] > _coconut_where_least_0 else _coconut_where_least_0 * 10  #107 (line in Coconut source)
    _coconut_where_low_1, _coconut_where_high_1 = _expanded_log(  #108 (line in Coconut source)
        opts.scaleExpand, _overridden(opts.scaleDomain, (_coconut_where_least_0, _coconut_where_most_0)))  #109 (line in Coconut source)
    _coconut_where_log_low_0 = _log_base(b, _coconut_where_low_1)  #111 (line in Coconut source)
    _coconut_where_length_1 = _log_base(b, _coconut_where_high_1) - _coconut_where_log_low_0 + eps  #112 (line in Coconut source)


    return _coconut_tail_call_of(_trained)((_coconut_where_low_1, _coconut_where_high_1),  #99 (line in Coconut source)
        lambda v: (_log_base(b, max(_coconut_where_least_0, v)) - _coconut_where_log_low_0) /  #101 (line in Coconut source)
        _coconut_where_length_1, lambda t: b**(_coconut_where_log_low_0 + t * _coconut_where_length_1),  #102 (line in Coconut source)
        _log_breaks(opts.scaleBreaks, b, _coconut_where_low_1, _coconut_where_high_1),  #103 (line in Coconut source)
        opts.scaleLabels)  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #98 (line in Coconut source)


def _log_base(b: float, x: float) -> float:  #115 (line in Coconut source)
    return math.log(x) / math.log(b)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_base)  #115 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    def _base(base: LogBase) -> float:  #118 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #118 (line in Coconut source)
            if _coconut.isinstance(base, _coconut.unhandled_data_type(Base2, 0)[0] or Base2) or _coconut.isinstance(base, _coconut.unhandled_data_type(BaseE, 0)[0] or BaseE) or _coconut.isinstance(base, _coconut.unhandled_data_type(Base10, 0)[0] or Base10):  #118 (line in Coconut source)
                pass  #118 (line in Coconut source)
            else:  #118 (line in Coconut source)
                _coconut.match_must_be_total(base)  #118 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Base2, 'Base2', 0)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, BaseE, 'BaseE', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Base10, 'Base10', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Base2, _coconut.typing.cast(Base2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        if _coconut.is_instance(base, _coconut_case_instance_1):  #120 (line in Coconut source)
            return 2.0  #120 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(BaseE, _coconut.typing.cast(BaseE, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(base, _coconut_case_instance_2):  #121 (line in Coconut source)
            return math.e  #121 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Base10, _coconut.typing.cast(Base10, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        if _coconut.is_instance(base, _coconut_case_instance_3):  #122 (line in Coconut source)
            return 10.0  #122 (line in Coconut source)


        raise _coconut.NotImplementedError  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_match_params('1 base', {"base": 'LogBase', "return": 'float'})  #118 (line in Coconut source)
    def _base(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Base2 if TYPE_CHECKING or _coconut_type(Base2) is _coconut_type else _coconut_checkable(Base2)):  #120 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Base2, 'Base2', 0)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #120 (line in Coconut source)
                        _coconut_match_check_1 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, Base2, 'Base2', 0, ())  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)

                return 2.0  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, BaseE if TYPE_CHECKING or _coconut_type(BaseE) is _coconut_type else _coconut_checkable(BaseE)):  #121 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, BaseE, 'BaseE', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #121 (line in Coconut source)
                        _coconut_match_check_1 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, BaseE, 'BaseE', 0, ())  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)

                return math.e  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Base10 if TYPE_CHECKING or _coconut_type(Base10) is _coconut_type else _coconut_checkable(Base10)):  #122 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Base10, 'Base10', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #122 (line in Coconut source)
                        _coconut_match_check_1 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, Base10, 'Base10', 0, ())  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)

                return 10.0  #122 (line in Coconut source)



        if not _coconut_match_check_1:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _base', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #118 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _log_breaks(breaks: BreaksSpec, b: float, low: float, high: float) -> _coconut.typing.Sequence[float]:  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(breaks, _coconut.unhandled_data_type(BreaksAt, 1)[0] or BreaksAt) or _coconut.isinstance(breaks, _coconut.unhandled_data_type(BreaksCount, 1)[0] or BreaksCount) or _coconut.isinstance(breaks, _coconut.unhandled_data_type(BreaksNice, 0)[0] or BreaksNice):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(breaks)  #125 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, BreaksAt, 'BreaksAt', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, BreaksCount, 'BreaksCount', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, BreaksNice, 'BreaksNice', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        if _coconut.isinstance(breaks, BreaksAt):  #127 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(BreaksAt)(breaks))[0]  #127 (line in Coconut source)
            return xs  #127 (line in Coconut source)
        if _coconut.isinstance(breaks, BreaksCount):  #128 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(BreaksCount)(breaks))[0]  #128 (line in Coconut source)
            return _sampled(b, low, high, n)  #128 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(BreaksNice, _coconut.typing.cast(BreaksNice, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        if _coconut.is_instance(breaks, _coconut_case_instance_4):  #129 (line in Coconut source)
            return _powers(b, low, high)  #129 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('1 breaks, b, low, high', {"breaks": 'BreaksSpec', "b": 'float', "low": 'float', "high": 'float', "return": '_coconut.typing.Sequence[float]'})  #125 (line in Coconut source)
    def _log_breaks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_2:  #127 (line in Coconut source)
            if _coconut_match_args_len == 4:  #127 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, BreaksAt if TYPE_CHECKING or _coconut_type(BreaksAt) is _coconut_type else _coconut_checkable(BreaksAt)):  #127 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, BreaksAt, 'BreaksAt', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_23[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_2 = True  #127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #127 (line in Coconut source)
                        _coconut_match_check_2 = None  #127 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, BreaksAt, 'BreaksAt', 1, ())  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #127 (line in Coconut source)

                return xs  #127 (line in Coconut source)

        if not _coconut_match_check_2:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("low" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("high" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #128 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("low")  #128 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("high")  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, BreaksCount if TYPE_CHECKING or _coconut_type(BreaksCount) is _coconut_type else _coconut_checkable(BreaksCount)):  #128 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_24, BreaksCount, 'BreaksCount', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_25  #128 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_26  #128 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_27  #128 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_2 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #128 (line in Coconut source)
                        _coconut_match_check_2 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_24, BreaksCount, 'BreaksCount', 1, ())  #128 (line in Coconut source)
            if _coconut_match_check_2:  #128 (line in Coconut source)
                n = _coconut_match_set_name_n  #128 (line in Coconut source)
                b = _coconut_match_set_name_b  #128 (line in Coconut source)
                low = _coconut_match_set_name_low  #128 (line in Coconut source)
                high = _coconut_match_set_name_high  #128 (line in Coconut source)

                return _coconut_tail_call_of(_sampled)(b, low, high, n)  #128 (line in Coconut source)

        if not _coconut_match_check_2:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("low" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("high" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #129 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("low")  #129 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("high")  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, BreaksNice if TYPE_CHECKING or _coconut_type(BreaksNice) is _coconut_type else _coconut_checkable(BreaksNice)):  #129 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_29, BreaksNice, 'BreaksNice', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_30  #129 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_31  #129 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_32  #129 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_2 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #129 (line in Coconut source)
                        _coconut_match_check_2 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_29, BreaksNice, 'BreaksNice', 0, ())  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                b = _coconut_match_set_name_b  #129 (line in Coconut source)
                low = _coconut_match_set_name_low  #129 (line in Coconut source)
                high = _coconut_match_set_name_high  #129 (line in Coconut source)

                return _coconut_tail_call_of(_powers)(b, low, high)  #129 (line in Coconut source)



        if not _coconut_match_check_2:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_breaks', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #125 (line in Coconut source)




def _powers(b: float, low: float, high: float) -> _coconut.typing.Sequence[float]:  #132 (line in Coconut source)
    """Whole powers, but not more than ten or so."""  #133 (line in Coconut source)
    _coconut_where_first_0 = math.floor(_log_base(b, low))  #137 (line in Coconut source)
    _coconut_where_last_0 = math.ceil(_log_base(b, high))  #138 (line in Coconut source)


    return tuple(  #134 (line in Coconut source)
        (b**k for k in range(_coconut_where_first_0, _coconut_where_last_0 + 1, max(1, -(-(_coconut_where_last_0 - _coconut_where_first_0 + 1) // 10)))))  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_powers)  #132 (line in Coconut source)


def _sampled(b: float, low: float, high: float, n: int) -> _coconut.typing.Sequence[float]:  #141 (line in Coconut source)
    _coconut_where_log_low_1 = _log_base(b, low)  #146 (line in Coconut source)
    _coconut_where_step_0 = (_log_base(b, high) - _coconut_where_log_low_1) / max(1, n - 1)  #147 (line in Coconut source)


    return ((low, high)  #142 (line in Coconut source)
        if n < 2  #143 (line in Coconut source)
        else tuple((b**(_coconut_where_log_low_1 + _coconut_where_step_0 * i) for i in range(n))))  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sampled)  #141 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _sqrt(opts: ScaleOpts, found: (_coconut.typing.Tuple[float, float])) -> TrainedScale:  #150 (line in Coconut source)
    _coconut_where_least_1, _coconut_where_most_1 = _overridden(opts.scaleDomain, found)  #158 (line in Coconut source)
    _coconut_where_low_2, _coconut_where_high_2 = _expanded(  #159 (line in Coconut source)
        opts.scaleExpand, (max(0, _coconut_where_least_1), max(0, _coconut_where_least_1, _coconut_where_most_1)))  #160 (line in Coconut source)
    _coconut_where_root_0 = math.sqrt(max(0, _coconut_where_low_2))  #162 (line in Coconut source)
    _coconut_where_length_2 = math.sqrt(max(_coconut_where_root_0, _coconut_where_high_2)) - _coconut_where_root_0 + eps  #163 (line in Coconut source)


    return _coconut_tail_call_of(_trained)((_coconut_where_low_2, _coconut_where_high_2),  #151 (line in Coconut source)
        lambda v: (math.sqrt(max(0, v)) - _coconut_where_root_0) /  #153 (line in Coconut source)
        _coconut_where_length_2, lambda t: (_coconut_where_root_0 + t * _coconut_where_length_2)**2,  #154 (line in Coconut source)
        chooseBreaks(opts.scaleBreaks, (_coconut_where_low_2, _coconut_where_high_2)),  #155 (line in Coconut source)
        opts.scaleLabels)  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sqrt)  #150 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _overridden(domain: Maybe[(_coconut.typing.Tuple[float, float])], found: (_coconut.typing.Tuple[float, float])) -> (_coconut.typing.Tuple[float, float]):  #166 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(found, ident, domain)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overridden)  #166 (line in Coconut source)


def _expanded(expand: Expand, found: (_coconut.typing.Tuple[float, float])) -> (_coconut.typing.Tuple[float, float]):  #170 (line in Coconut source)
    _coconut_where_room_0 = (found[1] - found[0]) * expand.expandMult + expand.expandAdd  #172 (line in Coconut source)


    return (found[0] - _coconut_where_room_0, found[1] + _coconut_where_room_0)  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expanded)  #170 (line in Coconut source)


def _expanded_log(expand: Expand, found: (_coconut.typing.Tuple[float, float])) -> (_coconut.typing.Tuple[float, float]):  #175 (line in Coconut source)
    _coconut_where_factor_0 = (found[1] / found[0])**expand.expandMult  #180 (line in Coconut source)


    return (found  #176 (line in Coconut source)
        if expand.expandMult <= 0  #177 (line in Coconut source)
        else (found[0] / _coconut_where_factor_0, found[1] * _coconut_where_factor_0))  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expanded_log)  #175 (line in Coconut source)


if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def chooseBreaks(breaks: BreaksSpec, domain: (_coconut.typing.Tuple[float, float])) -> _coconut.typing.Sequence[float]:  #183 (line in Coconut source)
        """Where an axis has ticks."""  #183 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #183 (line in Coconut source)
            if _coconut.isinstance(breaks, _coconut.unhandled_data_type(BreaksAt, 1)[0] or BreaksAt) or _coconut.isinstance(breaks, _coconut.unhandled_data_type(BreaksCount, 1)[0] or BreaksCount) or _coconut.isinstance(breaks, _coconut.unhandled_data_type(BreaksNice, 0)[0] or BreaksNice):  #183 (line in Coconut source)
                pass  #183 (line in Coconut source)
            else:  #183 (line in Coconut source)
                _coconut.match_must_be_total(breaks)  #183 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, BreaksAt, 'BreaksAt', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, BreaksCount, 'BreaksCount', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, BreaksNice, 'BreaksNice', 0)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        if _coconut.isinstance(breaks, BreaksAt):  #186 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(BreaksAt)(breaks))[0]  #186 (line in Coconut source)
            return xs  #186 (line in Coconut source)
        if _coconut.isinstance(breaks, BreaksCount):  #187 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(BreaksCount)(breaks))[0]  #187 (line in Coconut source)
            return niceTicks(domain, n)  #187 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(BreaksNice, _coconut.typing.cast(BreaksNice, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #188 (line in Coconut source)
        if _coconut.is_instance(breaks, _coconut_case_instance_5):  #188 (line in Coconut source)
            return niceTicks(domain, 5)  #188 (line in Coconut source)


        raise _coconut.NotImplementedError  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('1 breaks, domain', {"breaks": 'BreaksSpec', "domain": '(_coconut.typing.Tuple[float, float])', "return": '_coconut.typing.Sequence[float]'})  #183 (line in Coconut source)
    def chooseBreaks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """Where an axis has ticks."""  #183 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #183 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #183 (line in Coconut source)
        if not _coconut_match_check_3:  #186 (line in Coconut source)
            if _coconut_match_args_len == 2:  #186 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, BreaksAt if TYPE_CHECKING or _coconut_type(BreaksAt) is _coconut_type else _coconut_checkable(BreaksAt)):  #186 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, BreaksAt, 'BreaksAt', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_35[0]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_3 = True  #186 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #186 (line in Coconut source)
                        _coconut_match_check_3 = None  #186 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_34, BreaksAt, 'BreaksAt', 1, ())  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #186 (line in Coconut source)

                return xs  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, BreaksCount if TYPE_CHECKING or _coconut_type(BreaksCount) is _coconut_type else _coconut_checkable(BreaksCount)):  #187 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, BreaksCount, 'BreaksCount', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_37  #187 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_38[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_3 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #187 (line in Coconut source)
                        _coconut_match_check_3 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_36, BreaksCount, 'BreaksCount', 1, ())  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                n = _coconut_match_set_name_n  #187 (line in Coconut source)
                domain = _coconut_match_set_name_domain  #187 (line in Coconut source)

                return _coconut_tail_call_of(niceTicks)(domain, n)  #187 (line in Coconut source)

        if not _coconut_match_check_3:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, BreaksNice if TYPE_CHECKING or _coconut_type(BreaksNice) is _coconut_type else _coconut_checkable(BreaksNice)):  #188 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, BreaksNice, 'BreaksNice', 0)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_40  #188 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_3 = True  #188 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #188 (line in Coconut source)
                        _coconut_match_check_3 = None  #188 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_39, BreaksNice, 'BreaksNice', 0, ())  #188 (line in Coconut source)
            if _coconut_match_check_3:  #188 (line in Coconut source)
                domain = _coconut_match_set_name_domain  #188 (line in Coconut source)

                return _coconut_tail_call_of(niceTicks)(domain, 5)  #188 (line in Coconut source)



        if not _coconut_match_check_3:  #183 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def chooseBreaks', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #183 (line in Coconut source)




if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def niceTicks(domain: (_coconut.typing.Tuple[float, float]), want: int) -> _coconut.typing.Sequence[float]:  #191 (line in Coconut source)
        """
    niceTicks :: (Double, Double) -> Int -> [Double]
    -- round numbers, about so many
    """  #191 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #191 (line in Coconut source)
            if _coconut.isinstance(domain, _coconut.tuple) and _coconut.len(domain) == 2:  #191 (line in Coconut source)
                pass  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(domain, domain if not _coconut.isinstance(domain, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #191 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((domain,)))  #197 (line in Coconut source)
        _coconut_case_item_0 = domain  #197 (line in Coconut source)
        if _coconut.bool():  #197 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #197 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #197 (line in Coconut source)
            _coconut_case_low_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            _coconut_case_high_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            if not (math.isfinite(_coconut_case_low_0) and math.isfinite(_coconut_case_high_0)) or _coconut_case_low_0 == _coconut_case_high_0:  #200 (line in Coconut source)
                return (_coconut_case_low_0,)  #202 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((domain,)))  #203 (line in Coconut source)
        _coconut_case_item_1 = domain  #203 (line in Coconut source)
        if _coconut.bool():  #203 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #203 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #203 (line in Coconut source)
            _coconut_case_low_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            _coconut_case_high_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            if _coconut_case_low_1 > _coconut_case_high_1:  #203 (line in Coconut source)
                return niceTicks((_coconut_case_high_1, _coconut_case_low_1), want)  #203 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((domain,)))  #204 (line in Coconut source)
        if _coconut.isinstance(domain, _coconut.abc.Sequence) and _coconut.len(domain) == 2:  #204 (line in Coconut source)
            _coconut_case_low_2 = domain[0]  # pyright: ignore[reportGeneralTypeIssues]  #204 (line in Coconut source)
            _coconut_case_high_2 = domain[1]  # pyright: ignore[reportGeneralTypeIssues]  #204 (line in Coconut source)
            _coconut_where_step_1 = niceNum(niceNum(_coconut_case_high_2 - _coconut_case_low_2, False) / (max(2, want) - 1), True)  #206 (line in Coconut source)
            _coconut_where_first_1 = math.floor(_coconut_case_low_2 / _coconut_where_step_1) * _coconut_where_step_1  #207 (line in Coconut source)
            _coconut_where_last_1 = math.ceil(_coconut_case_high_2 / _coconut_where_step_1) * _coconut_where_step_1  #208 (line in Coconut source)


            return tuple((_coconut_where_first_1 + _coconut_where_step_1 * i for i in range(round((_coconut_where_last_1 - _coconut_where_first_1) / _coconut_where_step_1) + 1)))  #205 (line in Coconut source)

        raise _coconut.NotImplementedError  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('1 domain, want', {"domain": '(_coconut.typing.Tuple[float, float])', "want": 'int', "return": '_coconut.typing.Sequence[float]'})  #191 (line in Coconut source)
    def niceTicks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """
    niceTicks :: (Double, Double) -> Int -> [Double]
    -- round numbers, about so many
    """  #191 (line in Coconut source)
        while True:  #191 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #191 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
            if not _coconut_match_check_4:  #197 (line in Coconut source)
                if _coconut_match_args_len == 2:  #197 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #197 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 2):  #197 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_42[0]  #197 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_42[1]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_4 = True  #197 (line in Coconut source)
                if _coconut_match_check_4:  #197 (line in Coconut source)
                    low = _coconut_match_set_name_low  #197 (line in Coconut source)
                    high = _coconut_match_set_name_high  #197 (line in Coconut source)
                    if not (math.isfinite(low) and math.isfinite(high)) or low == high:  #200 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #197 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((low, high), _, if not (math.isfinite(low) and math.isfinite(high)) or low == high)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)

                        return (low,)  #202 (line in Coconut source)
                    else:  #200 (line in Coconut source)
                        _coconut_match_check_4 = False  #197 (line in Coconut source)

            if not _coconut_match_check_4:  #203 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("want" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #203 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("want")  #203 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 2):  #203 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_43[0]  #203 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_43[1]  #203 (line in Coconut source)
                        _coconut_match_set_name_want = _coconut_match_temp_44  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_4 = True  #203 (line in Coconut source)
                if _coconut_match_check_4:  #203 (line in Coconut source)
                    low = _coconut_match_set_name_low  #203 (line in Coconut source)
                    high = _coconut_match_set_name_high  #203 (line in Coconut source)
                    want = _coconut_match_set_name_want  #203 (line in Coconut source)
                    if low > high:  #203 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #203 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((low, high), want if low > high)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)

                        try:  #203 (line in Coconut source)
                            _coconut_tre_check_0 = niceTicks is _coconut_recursive_func_0  #203 (line in Coconut source)
                        except _coconut.NameError:  #203 (line in Coconut source)
                            _coconut_tre_check_0 = False  #203 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #203 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = ((high, low), want,), {}  #203 (line in Coconut source)
                            continue  #203 (line in Coconut source)
                        else:  #203 (line in Coconut source)
                            return _coconut_tail_call_of(niceTicks)((high, low), want)  #203 (line in Coconut source)

                    else:  #203 (line in Coconut source)
                        _coconut_match_check_4 = False  #203 (line in Coconut source)

            if not _coconut_match_check_4:  #204 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("want" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #204 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("want")  #204 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_45, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_45) == 2):  #204 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_45[0]  #204 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_45[1]  #204 (line in Coconut source)
                        _coconut_match_set_name_want = _coconut_match_temp_46  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_4 = True  #204 (line in Coconut source)
                if _coconut_match_check_4:  #204 (line in Coconut source)
                    low = _coconut_match_set_name_low  #204 (line in Coconut source)
                    high = _coconut_match_set_name_high  #204 (line in Coconut source)
                    want = _coconut_match_set_name_want  #204 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #204 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((low, high), want)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)

                    _coconut_where_step_1 = niceNum(niceNum(high - low, False) / (max(2, want) - 1), True)  #206 (line in Coconut source)
                    _coconut_where_first_1 = math.floor(low / _coconut_where_step_1) * _coconut_where_step_1  #207 (line in Coconut source)
                    _coconut_where_last_1 = math.ceil(high / _coconut_where_step_1) * _coconut_where_step_1  #208 (line in Coconut source)


                    return tuple((_coconut_where_first_1 + _coconut_where_step_1 * i for i in range(round((_coconut_where_last_1 - _coconut_where_first_1) / _coconut_where_step_1) + 1)))  #205 (line in Coconut source)


            if _coconut_match_check_4 is False:  #191 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def niceTicks', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)
            return None  #191 (line in Coconut source)

    _coconut_recursive_func_0 = niceTicks  #191 (line in Coconut source)



if TYPE_CHECKING:  #211 (line in Coconut source)
    def niceNum(x: float, nearest: bool) -> float:  #211 (line in Coconut source)
        """
    niceNum :: Double -> Bool -> Double
    -- 1, 2, 5, or 10 times a power of ten: the nearest, or the next one
    """  #211 (line in Coconut source)

        if x == 0:  #217 (line in Coconut source)
            return 1.0  #217 (line in Coconut source)
        _coconut_where_power_0 = 10.0**math.floor(_log_base(10, abs(x)))  #220 (line in Coconut source)
        _coconut_where_part_0 = abs(x) / _coconut_where_power_0  #221 (line in Coconut source)
        _coconut_where_nice_0 = (1 if  #222 (line in Coconut source)
            _coconut_where_part_0 < 1.5 else 2 if _coconut_where_part_0 < 3 else 5 if _coconut_where_part_0 < 7 else 10  #223 (line in Coconut source)
            ) if nearest else (  #224 (line in Coconut source)
            1 if _coconut_where_part_0 <= 1 else 2 if _coconut_where_part_0 <= 2 else 5 if _coconut_where_part_0 <= 5 else 10)  #225 (line in Coconut source)


        return math.copysign(1, x) * _coconut_where_nice_0 * _coconut_where_power_0  #219 (line in Coconut source)

else:  #211 (line in Coconut source)
    @_coconut_match_params('0 x, nearest', {"x": 'float', "nearest": 'bool', "return": 'float'})  #211 (line in Coconut source)
    def niceNum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """
    niceNum :: Double -> Bool -> Double
    -- 1, 2, 5, or 10 times a power of ten: the nearest, or the next one
    """  #211 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_5:  #217 (line in Coconut source)
            if _coconut_match_args_len == 2:  #217 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_5 = True  #217 (line in Coconut source)
            if _coconut_match_check_5:  #217 (line in Coconut source)

                return 1.0  #217 (line in Coconut source)

        if not _coconut_match_check_5:  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("nearest" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #218 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("nearest")  #218 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #218 (line in Coconut source)
                _coconut_match_set_name_nearest = _coconut_match_temp_48  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_5 = True  #218 (line in Coconut source)
            if _coconut_match_check_5:  #218 (line in Coconut source)
                x = _coconut_match_set_name_x  #218 (line in Coconut source)
                nearest = _coconut_match_set_name_nearest  #218 (line in Coconut source)

                _coconut_where_power_0 = 10.0**math.floor(_log_base(10, abs(x)))  #220 (line in Coconut source)
                _coconut_where_part_0 = abs(x) / _coconut_where_power_0  #221 (line in Coconut source)
                _coconut_where_nice_0 = (1 if  #224 (line in Coconut source)
                    _coconut_where_part_0 < 1.5 else 2 if _coconut_where_part_0 < 3 else 5 if _coconut_where_part_0 < 7 else 10  #223 (line in Coconut source)
                    ) if nearest else (  #224 (line in Coconut source)
                    1 if _coconut_where_part_0 <= 1 else 2 if _coconut_where_part_0 <= 2 else 5 if _coconut_where_part_0 <= 5 else 10)  #225 (line in Coconut source)


                return math.copysign(1, x) * _coconut_where_nice_0 * _coconut_where_power_0  #219 (line in Coconut source)


        if _coconut_match_check_5 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def niceNum', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




__all__ = [  #229 (line in Coconut source)
    "chooseBreaks",  #230 (line in Coconut source)
    "niceNum",  #231 (line in Coconut source)
    "niceTicks",  #232 (line in Coconut source)
    "train",  #233 (line in Coconut source)
    "TrainedScale"]  #234 (line in Coconut source)
