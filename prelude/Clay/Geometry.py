#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x77cc9354

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Geometry.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Geometry (from the clay package): sizes, positions, margins, and paddings.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from fractions import Fraction  #5 (line in Coconut source)

from prelude.Clay.Common import auto  #7 (line in Coconut source)
from prelude.Clay.Property import noCommas  #8 (line in Coconut source)
from prelude.Clay.Property import Value  #8 (line in Coconut source)
from prelude.Clay.Size import _length  #9 (line in Coconut source)
from prelude.Clay.Size import Length  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #10 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #10 (line in Coconut source)

#: data AspectRatio
#: -- a width divided by a height, or auto
if TYPE_CHECKING:  #14 (line in Coconut source)
    AspectRatio = _coconut.TypeAliasType("AspectRatio", '_coconut.typing.Union[Fraction, int, float, Value]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    AspectRatio = _coconut_type_alias('AspectRatio', '_coconut.typing.Union[Fraction, int, float, Value]', _coconut.globals())  #14 (line in Coconut source)



if TYPE_CHECKING:  #17 (line in Coconut source)
    @_coconut_tco  #17 (line in Coconut source)
    def _ratio(r: AspectRatio) -> Value:  #17 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #19 (line in Coconut source)
        if _coconut.is_instance(r, _coconut_case_instance_0):  #19 (line in Coconut source)
            _coconut_case_r_0 = r  #19 (line in Coconut source)
            return _coconut_case_r_0  #19 (line in Coconut source)
        _coconut_where_exact_0 = r if (isinstance)(r, Fraction) else Fraction(str(r))  #21 (line in Coconut source)


        #: size, top, left, bottom, right :: Size a -> Css
        return Value(f"{_coconut_where_exact_0.numerator}/{_coconut_where_exact_0.denominator}")  #20 (line in Coconut source)

else:  #17 (line in Coconut source)
    @_coconut_tco  #17 (line in Coconut source)
    @_coconut_match_params('0 r', {"r": 'AspectRatio', "return": 'Value'})  #17 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #17 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #17 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #17 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #17 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #17 (line in Coconut source)
        if not _coconut_match_check_0:  #19 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #19 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #19 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #19 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Value):  #19 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_0  #19 (line in Coconut source)
                    if not _coconut_match_kwargs:  #19 (line in Coconut source)
                        _coconut_match_check_0 = True  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)
                r = _coconut_match_set_name_r  #19 (line in Coconut source)

                return r  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #20 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #20 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #20 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #20 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_1  #20 (line in Coconut source)
                if not _coconut_match_kwargs:  #20 (line in Coconut source)
                    _coconut_match_check_0 = True  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                r = _coconut_match_set_name_r  #20 (line in Coconut source)

                _coconut_where_exact_0 = r if (isinstance)(r, Fraction) else Fraction(str(r))  #21 (line in Coconut source)



                return _coconut_tail_call_of(Value)(f"{_coconut_where_exact_0.numerator}/{_coconut_where_exact_0.denominator}")  #20 (line in Coconut source)


        if _coconut_match_check_0 is False:  #17 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio', _coconut_match_args, _coconut_match_kwargs)  #17 (line in Coconut source)




size: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "size"), 0, False))  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
top: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "top"), 0, False))  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)
left: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "left"), 0, False))  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
bottom: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "bottom"), 0, False))  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
right: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "right"), 0, False))  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)

#: width, height, minWidth, minHeight, maxWidth, maxHeight :: Size a -> Css
width: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "width"), 0, False))  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
height: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "height"), 0, False))  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
minWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "min-width"), 0, False))  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
minHeight: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "min-height"), 0, False))  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
maxWidth: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "max-width"), 0, False))  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
maxHeight: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "max-height"), 0, False))  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)

#: aspectRatio :: AspectRatio -> Css
aspectRatio: _coconut.typing.Callable[[AspectRatio], Css] = _coconut_base_compose(_ratio, (_coconut_partial(key, "aspect-ratio"), 0, False))  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def padding(a: Length, b: Length, c: Length, d: Length) -> Css:  #43 (line in Coconut source)
    """
    padding :: Size a -> Size a -> Size a -> Size a -> Css
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(key)("padding", _length(a), _length(b), _length(c), _length(d))  #47 (line in Coconut source)


#: paddingTop, paddingLeft, paddingRight, paddingBottom :: Size a -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(padding)  #43 (line in Coconut source)


paddingTop: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "padding-top"), 0, False))  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
paddingLeft: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "padding-left"), 0, False))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
paddingRight: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "padding-right"), 0, False))  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
paddingBottom: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "padding-bottom"), 0, False))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def margin(a: Length, b: Length, c: Length, d: Length) -> Css:  #57 (line in Coconut source)
    """
    margin :: Size a -> Size a -> Size a -> Size a -> Css
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(key)("margin", _length(a), _length(b), _length(c), _length(d))  #61 (line in Coconut source)


#: marginTop, marginLeft, marginRight, marginBottom :: Size a -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(margin)  #57 (line in Coconut source)


marginTop: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "margin-top"), 0, False))  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
marginLeft: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "margin-left"), 0, False))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
marginRight: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "margin-right"), 0, False))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
marginBottom: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "margin-bottom"), 0, False))  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def withFallback(x: AspectRatio, y: AspectRatio) -> Value:  #71 (line in Coconut source)
    """
    withFallback :: AspectRatio -> AspectRatio -> AspectRatio
    -- auto and a ratio, in either order: the ratio is for what doesn't have one of its own
    """  #75 (line in Coconut source)
    if (x == auto) == (y == auto):  #76 (line in Coconut source)
        raise ValueError("withFallback needs auto and a ratio, in either order")  #77 (line in Coconut source)
    return _coconut_tail_call_of(noCommas)((_ratio(x), _ratio(y)))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFallback)  #71 (line in Coconut source)


__all__ = [  #81 (line in Coconut source)
    "size",  #82 (line in Coconut source)
    "top",  #83 (line in Coconut source)
    "left",  #84 (line in Coconut source)
    "bottom",  #85 (line in Coconut source)
    "right",  #86 (line in Coconut source)
    "width",  #87 (line in Coconut source)
    "height",  #88 (line in Coconut source)
    "minWidth",  #89 (line in Coconut source)
    "minHeight",  #90 (line in Coconut source)
    "maxWidth",  #91 (line in Coconut source)
    "maxHeight",  #92 (line in Coconut source)
    "aspectRatio",  #93 (line in Coconut source)
    "paddingTop",  #94 (line in Coconut source)
    "paddingLeft",  #95 (line in Coconut source)
    "paddingRight",  #96 (line in Coconut source)
    "paddingBottom",  #97 (line in Coconut source)
    "marginTop",  #98 (line in Coconut source)
    "marginLeft",  #99 (line in Coconut source)
    "marginRight",  #100 (line in Coconut source)
    "marginBottom",  #101 (line in Coconut source)
    "AspectRatio",  #102 (line in Coconut source)
    "padding",  #103 (line in Coconut source)
    "margin",  #104 (line in Coconut source)
    "withFallback"]  #105 (line in Coconut source)
