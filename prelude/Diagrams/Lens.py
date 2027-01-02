#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e5f7f50

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Diagrams/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Lens (the diagrams-contrib package): optics for parts of diagrams
that don't have any of their own.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #9 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #10 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #11 (line in Coconut source)
from prelude.Control.Lens.Prism import prism_  #12 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #13 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #13 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #13 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Diagrams.BoundingBox import BoundingBox  #15 (line in Coconut source)
from prelude.Diagrams.BoundingBox import emptyBox  #15 (line in Coconut source)
from prelude.Diagrams.BoundingBox import fromCorners  #15 (line in Coconut source)
from prelude.Diagrams.BoundingBox import getCorners  #15 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveTo  #16 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #17 (line in Coconut source)
from prelude.Diagrams.Core.Types import location  #18 (line in Coconut source)
from prelude.Diagrams.Located import at  #19 (line in Coconut source)
from prelude.Diagrams.Located import viewLoc  #19 (line in Coconut source)
from prelude.Diagrams.Segment import bezier3  #20 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #20 (line in Coconut source)
from prelude.Diagrams.Segment import fromFixedSeg  #20 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #20 (line in Coconut source)
from prelude.Diagrams.Segment import mkFixedSeg  #20 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #20 (line in Coconut source)
from prelude.Diagrams.Segment import straight  #20 (line in Coconut source)
from prelude.Diagrams.Trail import lineFromSegments  #29 (line in Coconut source)
from prelude.Diagrams.Trail import lineSegments  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _with_corners(func: _coconut.typing.Callable[[T.Any], T.Any], box: BoundingBox) -> T.Any:  #32 (line in Coconut source)
    _coconut_case_match_to_0 = getCorners(box)  #33 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #34 (line in Coconut source)
        _coconut_match_set_name_lower = _coconut.unmatched  #34 (line in Coconut source)
        _coconut_match_set_name_upper = _coconut.unmatched  #34 (line in Coconut source)
        lower = _coconut.unmatched  #34 (line in Coconut source)
        upper = _coconut.unmatched  #34 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #34 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #34 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #34 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #34 (line in Coconut source)
                _coconut_match_set_name_lower = _coconut_match_temp_1[0]  #34 (line in Coconut source)
                _coconut_match_set_name_upper = _coconut_match_temp_1[1]  #34 (line in Coconut source)
                _coconut_case_match_check_0 = True  #34 (line in Coconut source)
    if _coconut_case_match_check_0:  #34 (line in Coconut source)
        lower = _coconut_match_set_name_lower  #34 (line in Coconut source)
        upper = _coconut_match_set_name_upper  #34 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #34 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((lower, upper))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #34 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(fromCorners, func(lower), func(upper))  #34 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #35 (line in Coconut source)
        if TYPE_CHECKING:  #35 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #35 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #35 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #35 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #35 (line in Coconut source)
                _coconut_case_match_check_0 = True  #35 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #35 (line in Coconut source)
            return _coconut_tail_call_of(pure)(emptyBox)  #35 (line in Coconut source)


    #: _corners :: Traversal' (BoundingBox v n) (Point v n)
    #: -- the least and the greatest corner
    if _coconut_case_match_check_0 is False:  #33 (line in Coconut source)
        if TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #33 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #33 (line in Coconut source)
                _coconut.match_already_handled()  #33 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #33 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #33 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #33 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #33 (line in Coconut source)
                    _coconut.match_already_handled()  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #33 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #33 (line in Coconut source)
            else:  #33 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #33 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #33 (line in Coconut source)

    raise _coconut_MatchError('match getCorners(box):', _coconut_case_match_to_0)  #33 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_corners)  #32 (line in Coconut source)


_corners: Traversal = _coconut_partial(plain, _with_corners)  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: _location :: Lens' (Subdiagram b v n m) (Point v n)
_location: Lens = lens(location, lambda x, p: moveTo(p, x))  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

#: _Loc :: Iso (Located a) (Located a') (Point (V a) (N a), a) (Point (V a') (N a'), a')
if TYPE_CHECKING:  #46 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(at(x, p)) for [p, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #46 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #46 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #46 (line in Coconut source)
            p = _coconut.unmatched  #46 (line in Coconut source)
            x = _coconut.unmatched  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, x))', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #46 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, x))', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_match_temp_3[0]  #46 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_3[1]  #46 (line in Coconut source)
        if _coconut_match_kwargs:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((p, x))', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)
        p = _coconut_match_set_name_p  #46 (line in Coconut source)
        x = _coconut_match_set_name_x  #46 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #46 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)
        return _coconut_tail_call_of(at)(x, p)  #46 (line in Coconut source)

_Loc: Iso = iso(viewLoc, (((lambda _coconut_lambda_arg_0: ([(at(x, p)) for [p, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)

#: _mkFixedSeg :: Iso' (Located (Segment Closed v n)) (FixedSegment v n)
_mkFixedSeg: Iso = iso(mkFixedSeg, fromFixedSeg)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def _from_straight(x: Segment) -> Maybe[Vector]:  #52 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        if _coconut.isinstance(x, Linear):  #54 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(Linear)(x))[0]  #54 (line in Coconut source)
            return Just(v)  #54 (line in Coconut source)
        return nothing  #55 (line in Coconut source)


#: _straight :: Prism' (Segment Closed v n) (v n)
else:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Segment', "return": 'Maybe[Vector]'})  #52 (line in Coconut source)
    def _from_straight(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear)):  #54 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_5[0]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #54 (line in Coconut source)
                        _coconut_match_check_0 = None  #54 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Linear, 'Linear', 1, ())  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                v = _coconut_match_set_name_v  #54 (line in Coconut source)

                return _coconut_tail_call_of(Just)(v)  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)

                return nothing  #55 (line in Coconut source)




        if not _coconut_match_check_0:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_straight', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #52 (line in Coconut source)




_straight: Prism = prism_(straight, _from_straight)  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def _from_bezier3(x: Segment) -> Maybe[(_coconut.typing.Tuple[Vector, Vector, Vector])]:  #62 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        if _coconut.isinstance(x, Cubic):  #64 (line in Coconut source)
            c1 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(x))[0]  #64 (line in Coconut source)
            c2 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(x))[1]  #64 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(x))[2]  #64 (line in Coconut source)
            return Just((c1, c2, v))  #64 (line in Coconut source)
        return nothing  #65 (line in Coconut source)


#: _bezier3 :: Prism' (Segment Closed v n) (v n, v n, v n)
else:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Segment', "return": 'Maybe[(_coconut.typing.Tuple[Vector, Vector, Vector])]'})  #62 (line in Coconut source)
    def _from_bezier3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Cubic if TYPE_CHECKING or _coconut_type(Cubic) is _coconut_type else _coconut_checkable(Cubic)):  #64 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_c1 = _coconut_match_temp_7[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_c2 = _coconut_match_temp_7[1]  #64 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_7[2]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #64 (line in Coconut source)
                        _coconut_match_check_1 = None  #64 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Cubic, 'Cubic', 3, ())  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #64 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #64 (line in Coconut source)
                v = _coconut_match_set_name_v  #64 (line in Coconut source)

                return _coconut_tail_call_of(Just)((c1, c2, v))  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)

                return nothing  #65 (line in Coconut source)




        if not _coconut_match_check_1:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_bezier3', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #62 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(bezier3(c1, c2, v)) for [c1, c2, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #69 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_set_name_c1 = _coconut.unmatched  #69 (line in Coconut source)
            _coconut_match_set_name_c2 = _coconut.unmatched  #69 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #69 (line in Coconut source)
            c1 = _coconut.unmatched  #69 (line in Coconut source)
            c2 = _coconut.unmatched  #69 (line in Coconut source)
            v = _coconut.unmatched  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c1, c2, v))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_args[0]  #69 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 3)):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c1, c2, v))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_set_name_c1 = _coconut_match_temp_8[0]  #69 (line in Coconut source)
        _coconut_match_set_name_c2 = _coconut_match_temp_8[1]  #69 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_match_temp_8[2]  #69 (line in Coconut source)
        if _coconut_match_kwargs:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c1, c2, v))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        c1 = _coconut_match_set_name_c1  #69 (line in Coconut source)
        c2 = _coconut_match_set_name_c2  #69 (line in Coconut source)
        v = _coconut_match_set_name_v  #69 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #69 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c1, c2, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
        return _coconut_tail_call_of(bezier3)(c1, c2, v)  #69 (line in Coconut source)

_bezier3: Prism = prism_((((lambda _coconut_lambda_arg_0: ([(bezier3(c1, c2, v)) for [c1, c2, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _from_bezier3)  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)

#: _lineSegments :: Iso' (Trail' Line v n) [Segment Closed v n]
_lineSegments: Iso = iso(lineSegments, lineFromSegments)  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)


__all__ = [  #75 (line in Coconut source)
    "_corners",  #76 (line in Coconut source)
    "_location",  #77 (line in Coconut source)
    "_Loc",  #78 (line in Coconut source)
    "_mkFixedSeg",  #79 (line in Coconut source)
    "_straight",  #80 (line in Coconut source)
    "_bezier3",  #81 (line in Coconut source)
    "_lineSegments"]  #82 (line in Coconut source)
