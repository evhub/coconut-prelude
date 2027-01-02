#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65d3ffdc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Distribution/Version.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Version: versions of packages, and ranges of them.

    range = fromJust(simpleParsec(VersionRange, ">=1.2 && <2 || ==3.*"))
    withinRange(mkVersion([1, 5]), range)  # True
    withinRange(mkVersion([2, 0]), range)  # False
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



from prelude.Distribution.Types import Version as _V  #9 (line in Coconut source)
from prelude.Distribution.Types import VersionInterval as _I  #10 (line in Coconut source)
from prelude.Distribution.Types import VersionRange as _R  #11 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Version")  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Distribution.Types.Version import *  # NOQA (re-exported)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #12 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.VersionInterval")  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import *  # NOQA (re-exported)  #13 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #13 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.VersionRange")  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import *  # NOQA (re-exported)  #14 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #15 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import InclusiveBound  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import LowerBound  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import UpperBound  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import VersionInterval  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import asVersionIntervals  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import fromVersionIntervals  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import normaliseVersionRange2  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import relaxHeadInterval  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import relaxLastInterval  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import toVersionIntervals  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import EarlierVersion  #28 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import MajorBoundVersion  #28 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import OrLaterVersion  #28 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import VersionRange  #28 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import anyVersion  #28 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import intersectVersionRanges  #28 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import majorUpperBound  #28 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import mapVersionRange  #28 (line in Coconut source)
from prelude.base.types import Just  #38 (line in Coconut source)
from prelude.base.types import Maybe  #38 (line in Coconut source)
from prelude.base.types import nothing  #38 (line in Coconut source)


def isAnyVersion(vr: VersionRange) -> bool:  #41 (line in Coconut source)
    """
    isAnyVersion :: VersionRange -> Bool
    -- whether every version is in it
    """  #45 (line in Coconut source)
    return list(asVersionIntervals(vr)) == list(asVersionIntervals(anyVersion))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAnyVersion)  #41 (line in Coconut source)


def isNoVersion(vr: VersionRange) -> bool:  #49 (line in Coconut source)
    """
    isNoVersion :: VersionRange -> Bool
    -- whether no version is in it
    """  #53 (line in Coconut source)
    return not asVersionIntervals(vr)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNoVersion)  #49 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def _single(intervals: _coconut.typing.Sequence[VersionInterval]) -> Maybe[Version]:  #57 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, VersionInterval, 'VersionInterval', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LowerBound, 'LowerBound', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InclusiveBound, 'InclusiveBound', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, UpperBound, 'UpperBound', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((intervals,)))  #59 (line in Coconut source)
        _coconut_case_item_0 = intervals  #59 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(InclusiveBound, _coconut.typing.cast(InclusiveBound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(InclusiveBound, _coconut.typing.cast(InclusiveBound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.bool():  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #59 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #59 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, VersionInterval)  #59 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(VersionInterval)(_coconut_case_item_1))[0]  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, LowerBound)  #59 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(LowerBound)(_coconut_case_item_2))[1]  #59 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_0)  #59 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(VersionInterval)(_coconut_case_item_1))[1]  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, UpperBound)  #59 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(UpperBound)(_coconut_case_item_4))[1]  #59 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_1)  #59 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(LowerBound)(_coconut_case_item_2))[0]  #59 (line in Coconut source)
            u = _coconut.data_fields_tuple(_coconut.fields_of(UpperBound)(_coconut_case_item_4))[0]  #59 (line in Coconut source)
            if (u == v):  #60 (line in Coconut source)
                return Just(v)  #61 (line in Coconut source)
        return nothing  #62 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('1 intervals', {"intervals": '_coconut.typing.Sequence[VersionInterval]', "return": 'Maybe[Version]'})  #57 (line in Coconut source)
    def _single(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1):  #59 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, VersionInterval if TYPE_CHECKING or _coconut_type(VersionInterval) is _coconut_type else _coconut_checkable(VersionInterval)):  #59 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, VersionInterval, 'VersionInterval', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #59 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #59 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_2[1]  #59 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_3, LowerBound if TYPE_CHECKING or _coconut_type(LowerBound) is _coconut_type else _coconut_checkable(LowerBound))) and (_coconut.isinstance(_coconut_match_temp_4, UpperBound if TYPE_CHECKING or _coconut_type(UpperBound) is _coconut_type else _coconut_checkable(UpperBound))):  #59 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, LowerBound, 'LowerBound', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, UpperBound, 'UpperBound', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                                if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #59 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_5[0]  #59 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_match_temp_5[1]  #59 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_6[0]  #59 (line in Coconut source)
                                    _coconut_match_temp_8 = _coconut_match_temp_6[1]  #59 (line in Coconut source)
                                    if (_coconut.isinstance(_coconut_match_temp_7, InclusiveBound if TYPE_CHECKING or _coconut_type(InclusiveBound) is _coconut_type else _coconut_checkable(InclusiveBound))) and (_coconut.isinstance(_coconut_match_temp_8, InclusiveBound if TYPE_CHECKING or _coconut_type(InclusiveBound) is _coconut_type else _coconut_checkable(InclusiveBound))):  #59 (line in Coconut source)
                                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, InclusiveBound, 'InclusiveBound', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, InclusiveBound, 'InclusiveBound', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #59 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #59 (line in Coconut source)
                                            _coconut_match_check_0 = None  #59 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_7, InclusiveBound, 'InclusiveBound', 0, ())  #59 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #59 (line in Coconut source)
                                    _coconut_match_check_0 = None  #59 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_3, LowerBound, 'LowerBound', 2, ())  #59 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #59 (line in Coconut source)
                            _coconut_match_check_0 = None  #59 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, VersionInterval, 'VersionInterval', 2, ())  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                v = _coconut_match_set_name_v  #59 (line in Coconut source)
                u = _coconut_match_set_name_u  #59 (line in Coconut source)
                if (u == v):  #60 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #59 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([VersionInterval(LowerBound(v, InclusiveBound()), UpperBound(u, InclusiveBound()))] if (u == v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(v)  #61 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_0 = False  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return nothing  #62 (line in Coconut source)



        if not _coconut_match_check_0:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _single', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #57 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def isSpecificVersion(vr: VersionRange) -> Maybe[Version]:  #65 (line in Coconut source)
    """
    isSpecificVersion :: VersionRange -> Maybe Version
    -- the version, if only one is in it
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(_single)(asVersionIntervals(vr))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSpecificVersion)  #65 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def simplifyVersionRange(vr: VersionRange) -> VersionRange:  #73 (line in Coconut source)
    """
    simplifyVersionRange :: VersionRange -> VersionRange
    -- an equal one without anything unneeded, except that empty ones stay as
    --  they are
    """  #78 (line in Coconut source)
    if isNoVersion(vr):  #79 (line in Coconut source)
        return vr  #79 (line in Coconut source)
    return _coconut_tail_call_of(normaliseVersionRange2)(vr)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplifyVersionRange)  #73 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def removeUpperBound(vr: VersionRange) -> VersionRange:  #82 (line in Coconut source)
    """
    removeUpperBound :: VersionRange -> VersionRange
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(fromVersionIntervals)(relaxLastInterval(toVersionIntervals(vr)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeUpperBound)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def removeLowerBound(vr: VersionRange) -> VersionRange:  #89 (line in Coconut source)
    """
    removeLowerBound :: VersionRange -> VersionRange
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(fromVersionIntervals)(relaxHeadInterval(toVersionIntervals(vr)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeLowerBound)  #89 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def _caret(func: _coconut.typing.Callable[[Version], VersionRange], vr: VersionRange) -> VersionRange:  #96 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, MajorBoundVersion, 'MajorBoundVersion', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut.isinstance(vr, MajorBoundVersion):  #98 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(MajorBoundVersion)(vr))[0]  #98 (line in Coconut source)
            return func(v)  #98 (line in Coconut source)
        return vr  #99 (line in Coconut source)


else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('0 func, vr', {"func": '_coconut.typing.Callable[[Version], VersionRange]', "vr": 'VersionRange', "return": 'VersionRange'})  #96 (line in Coconut source)
    def _caret(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #98 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #98 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, MajorBoundVersion if TYPE_CHECKING or _coconut_type(MajorBoundVersion) is _coconut_type else _coconut_checkable(MajorBoundVersion)):  #98 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, MajorBoundVersion, 'MajorBoundVersion', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_12[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #98 (line in Coconut source)
                        _coconut_match_check_1 = None  #98 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, MajorBoundVersion, 'MajorBoundVersion', 1, ())  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                func = _coconut_match_set_name_func  #98 (line in Coconut source)
                v = _coconut_match_set_name_v  #98 (line in Coconut source)

                return _coconut_tail_call_of(func)(v)  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("vr" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("vr")  #99 (line in Coconut source)
                _coconut_match_set_name_vr = _coconut_match_temp_13  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                vr = _coconut_match_set_name_vr  #99 (line in Coconut source)

                return vr  #99 (line in Coconut source)



        if not _coconut_match_check_1:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _caret', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #96 (line in Coconut source)




@_coconut_tco  #102 (line in Coconut source)
def transformCaret(vr: VersionRange) -> VersionRange:  #102 (line in Coconut source)
    """
    transformCaret :: VersionRange -> VersionRange
    -- with >=v && <u for each ^>=v
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(mapVersionRange)(_coconut_lambda_partial(  #107 (line in Coconut source)
        _caret,  #108 (line in Coconut source)
            lambda v: intersectVersionRanges(  #109 (line in Coconut source)
                OrLaterVersion(v), EarlierVersion(majorUpperBound(v)))),  #110 (line in Coconut source)
        vr)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformCaret)  #102 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def transformCaretUpper(vr: VersionRange) -> VersionRange:  #117 (line in Coconut source)
    """
    transformCaretUpper :: VersionRange -> VersionRange
    -- with >=v for each ^>=v
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(mapVersionRange)(_coconut_partial(_caret, OrLaterVersion), vr)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformCaretUpper)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def transformCaretLower(vr: VersionRange) -> VersionRange:  #125 (line in Coconut source)
    """
    transformCaretLower :: VersionRange -> VersionRange
    -- with the upper bound of each ^>=v alone
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(mapVersionRange)(_coconut_partial(_caret, _coconut_base_compose(majorUpperBound, (EarlierVersion, 0, False))), vr)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformCaretLower)  #125 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "isAnyVersion",  #134 (line in Coconut source)
    "isNoVersion",  #135 (line in Coconut source)
    "isSpecificVersion",  #136 (line in Coconut source)
    "simplifyVersionRange",  #137 (line in Coconut source)
    "removeUpperBound",  #138 (line in Coconut source)
    "removeLowerBound",  #139 (line in Coconut source)
    "transformCaret",  #140 (line in Coconut source)
    "transformCaretUpper",  #141 (line in Coconut source)
    "transformCaretLower"]  #142 (line in Coconut source)
__all__.extend(_V.__all__)  # NOQA (re-exported; pyright reads this form)  #144 (line in Coconut source)
__all__.extend(_R.__all__)  # NOQA (re-exported; pyright reads this form)  #145 (line in Coconut source)
__all__.extend(_I.__all__)  # NOQA (re-exported; pyright reads this form)  #146 (line in Coconut source)
