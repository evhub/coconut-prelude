#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x985ef378

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Background.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Background (from the clay package): backgrounds.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Clay.Box import BoxType  #7 (line in Coconut source)
from prelude.Clay.Color import Colored  #8 (line in Coconut source)
from prelude.Clay.Property import noCommas  #9 (line in Coconut source)
from prelude.Clay.Property import Number  #9 (line in Coconut source)
from prelude.Clay.Property import value  #9 (line in Coconut source)
from prelude.Clay.Property import Value  #9 (line in Coconut source)
from prelude.Clay.Size import _angle  #10 (line in Coconut source)
from prelude.Clay.Size import _length  #10 (line in Coconut source)
from prelude.Clay.Size import Angle  #10 (line in Coconut source)
from prelude.Clay.Size import Length  #10 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #11 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #11 (line in Coconut source)

#: backgroundColor :: Color -> Css
backgroundColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "background-color")  #14 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #14 (line in Coconut source)


class BackgroundPosition(Value):  #17 (line in Coconut source)
    """
    newtype BackgroundPosition = BackgroundPosition Value
    -- it can be inherit too
    """  #21 (line in Coconut source)


#: backgroundPosition :: BackgroundPosition -> Css
backgroundPosition: _coconut.typing.Callable[[BackgroundPosition], Css] = _coconut_partial(key, "background-position")  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)

#: backgroundPositions :: [BackgroundPosition] -> Css
backgroundPositions: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundPosition]], Css] = lambda xs: key(  #28 (line in Coconut source)
    "background-position", list(xs))  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)


class BackgroundSize(Value):  #33 (line in Coconut source)
    """
    newtype BackgroundSize = BackgroundSize Value
    -- it can be inherit, contain too
    """  #37 (line in Coconut source)


#: cover :: BackgroundSize
cover: BackgroundSize = BackgroundSize("cover")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)

#: backgroundSize :: BackgroundSize -> Css
backgroundSize: _coconut.typing.Callable[[BackgroundSize], Css] = _coconut_partial(key, "background-size")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: backgroundSizes :: [BackgroundSize] -> Css
backgroundSizes: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundSize]], Css] = lambda xs: key("background-size", list(xs))  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


class BackgroundRepeat(Value):  #50 (line in Coconut source)
    """
    newtype BackgroundRepeat = BackgroundRepeat Value
    -- it can be inherit, none too
    """  #54 (line in Coconut source)


#: repeat, space, round, noRepeat :: BackgroundRepeat
repeat: BackgroundRepeat = BackgroundRepeat("repeat")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
space: BackgroundRepeat = BackgroundRepeat("space")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
round: BackgroundRepeat = BackgroundRepeat("round")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
noRepeat: BackgroundRepeat = BackgroundRepeat("no-repeat")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

#: backgroundRepeat :: BackgroundRepeat -> Css
backgroundRepeat: _coconut.typing.Callable[[BackgroundRepeat], Css] = _coconut_partial(key, "background-repeat")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)

#: backgroundRepeats :: [BackgroundRepeat] -> Css
backgroundRepeats: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundRepeat]], Css] = lambda xs: key("background-repeat", list(xs))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


class BackgroundImage(Value):  #70 (line in Coconut source)
    """
    newtype BackgroundImage = BackgroundImage Value
    -- it can be inherit, none too
    """  #74 (line in Coconut source)


#: backgroundImage :: BackgroundImage -> Css
backgroundImage: _coconut.typing.Callable[[BackgroundImage], Css] = _coconut_partial(key, "background-image")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

#: backgroundImages :: [BackgroundImage] -> Css
backgroundImages: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundImage]], Css] = lambda xs: key("background-image", list(xs))  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


class BackgroundOrigin(Value):  #84 (line in Coconut source)
    """
    newtype BackgroundOrigin = BackgroundOrigin Value
    -- it can be inherit too
    """  #88 (line in Coconut source)


#: backgroundOrigin :: BackgroundOrigin -> Css
backgroundOrigin: _coconut.typing.Callable[[BackgroundOrigin], Css] = _coconut_partial(key, "background-origin")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)

#: backgroundOrigins :: [BackgroundOrigin] -> Css
backgroundOrigins: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundOrigin]], Css] = lambda xs: key("background-origin", list(xs))  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


class BackgroundClip(Value):  #98 (line in Coconut source)
    """
    newtype BackgroundClip = BackgroundClip Value
    -- it can be inherit too
    """  #102 (line in Coconut source)


#: backgroundClip :: BackgroundClip -> Css
backgroundClip: _coconut.typing.Callable[[BackgroundClip], Css] = _coconut_partial(key, "background-clip")  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

#: backgroundClips :: [BackgroundClip] -> Css
backgroundClips: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundClip]], Css] = lambda xs: key("background-clip", list(xs))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)


class BackgroundAttachment(Value):  #112 (line in Coconut source)
    """
    newtype BackgroundAttachment = BackgroundAttachment Value
    -- it can be inherit too
    """  #116 (line in Coconut source)


#: attachFixed, attachScroll :: BackgroundAttachment
attachFixed: BackgroundAttachment = BackgroundAttachment("fixed")  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)
attachScroll: BackgroundAttachment = BackgroundAttachment("scroll")  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)

#: backgroundAttachment :: BackgroundAttachment -> Css
backgroundAttachment: _coconut.typing.Callable[[BackgroundAttachment], Css] = _coconut_partial(key, "background-attachment")  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)

#: backgroundAttachments :: [BackgroundAttachment] -> Css
backgroundAttachments: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundAttachment]], Css] = lambda xs: key(  #127 (line in Coconut source)
    "background-attachment", list(xs))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


class Side(Value):  #132 (line in Coconut source)
    """
    newtype Side = Side Value
    -- it can be inherit too
    """  #136 (line in Coconut source)


#: sideTop, sideLeft, sideRight, sideBottom, sideCenter, sideMiddle :: Side
sideTop: Side = Side("top")  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)
sideLeft: Side = Side("left")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)
sideRight: Side = Side("right")  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
sideBottom: Side = Side("bottom")  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)
sideCenter: Side = Side("center")  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)
sideMiddle: Side = Side("middle")  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


class Direction(Value):  #148 (line in Coconut source)
    """
    newtype Direction = Direction Value
    """  #151 (line in Coconut source)


class Location(Value):  #154 (line in Coconut source)
    """
    newtype Location = Location Value
    """  #157 (line in Coconut source)


#: background :: Background a => a -> Css
#: -- a color, a position, a size, an image, and so on, a tuple of those, or a list
background: _coconut.typing.Callable[[T.Any], Css] = _coconut_partial(key, "background")  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


def placed(x: Side, y: Side) -> BackgroundPosition:  #165 (line in Coconut source)
    """
    placed :: Side -> Side -> BackgroundPosition
    """  #168 (line in Coconut source)
    return BackgroundPosition(noCommas((x, y)).unValue)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(placed)  #165 (line in Coconut source)


def positioned(x: Length, y: Length) -> BackgroundPosition:  #172 (line in Coconut source)
    """
    positioned :: Size a -> Size a -> BackgroundPosition
    """  #175 (line in Coconut source)
    return BackgroundPosition(noCommas((_length(x), _length(y))).unValue)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(positioned)  #172 (line in Coconut source)


def by(x: Length, y: Length) -> BackgroundSize:  #179 (line in Coconut source)
    """
    by :: Size a -> Size b -> BackgroundSize
    """  #182 (line in Coconut source)
    return BackgroundSize(noCommas((_length(x), _length(y))).unValue)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(by)  #179 (line in Coconut source)


def xyRepeat(x: BackgroundRepeat, y: BackgroundRepeat) -> BackgroundRepeat:  #186 (line in Coconut source)
    """
    xyRepeat :: BackgroundRepeat -> BackgroundRepeat -> BackgroundRepeat
    """  #189 (line in Coconut source)
    return BackgroundRepeat(noCommas((x, y)).unValue)  #190 (line in Coconut source)


#: repeatX, repeatY :: BackgroundRepeat
if not TYPE_CHECKING: _coconut_lazy_annotate_def(xyRepeat)  #186 (line in Coconut source)


repeatX: BackgroundRepeat = xyRepeat(repeat, noRepeat)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)
repeatY: BackgroundRepeat = xyRepeat(noRepeat, repeat)  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


def url(s: str) -> BackgroundImage:  #198 (line in Coconut source)
    """
    url :: Text -> BackgroundImage
    """  #201 (line in Coconut source)
    return BackgroundImage(f'url("{s}")')  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(url)  #198 (line in Coconut source)


def origin(b: BoxType) -> BackgroundOrigin:  #205 (line in Coconut source)
    """
    origin :: BoxType -> BackgroundOrigin
    """  #208 (line in Coconut source)
    return BackgroundOrigin(value(b).unValue)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(origin)  #205 (line in Coconut source)


def boxClip(b: BoxType) -> BackgroundClip:  #212 (line in Coconut source)
    """
    boxClip :: BoxType -> BackgroundClip
    """  #215 (line in Coconut source)
    return BackgroundClip(value(b).unValue)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxClip)  #212 (line in Coconut source)


def straight(side: Side) -> Direction:  #219 (line in Coconut source)
    """
    straight :: Side -> Direction
    """  #222 (line in Coconut source)
    return Direction(value(side).unValue)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(straight)  #219 (line in Coconut source)


def angular(angle: _coconut.typing.Union[Angle, Number]) -> Direction:  #226 (line in Coconut source)
    """
    angular :: Angle a -> Direction
    """  #229 (line in Coconut source)
    return Direction(_angle(angle).unValue)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(angular)  #226 (line in Coconut source)


if TYPE_CHECKING:  #233 (line in Coconut source)
    def location(x: T.Any) -> Location:  #233 (line in Coconut source)
        """
    location :: Loc a => a -> Location
    -- a side, a length, or a pair of those
    """  #233 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #239 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #239 (line in Coconut source)
            _coconut_case_x_0 = x  #239 (line in Coconut source)
            return Location(_coconut_case_x_0.unValue)  #239 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2:  #240 (line in Coconut source)
            _coconut_case_x_1 = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #240 (line in Coconut source)
            y = x[1]  # pyright: ignore[reportGeneralTypeIssues]  #240 (line in Coconut source)
            return Location(noCommas((location(_coconut_case_x_1), location(y))).unValue)  #240 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #241 (line in Coconut source)
        return Location(value(_length(_coconut_case_x_2)).unValue)  #241 (line in Coconut source)


else:  #233 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Location'})  #233 (line in Coconut source)
    def location(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)
        """
    location :: Loc a => a -> Location
    -- a side, a length, or a pair of those
    """  #233 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
        if not _coconut_match_check_0:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #239 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Value):  #239 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #239 (line in Coconut source)
                    if not _coconut_match_kwargs:  #239 (line in Coconut source)
                        _coconut_match_check_0 = True  #239 (line in Coconut source)
            if _coconut_match_check_0:  #239 (line in Coconut source)
                x = _coconut_match_set_name_x  #239 (line in Coconut source)

                return Location(x.unValue)  #239 (line in Coconut source)

        if not _coconut_match_check_0:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #240 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #240 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #240 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[1]  #240 (line in Coconut source)
                    if not _coconut_match_kwargs:  #240 (line in Coconut source)
                        _coconut_match_check_0 = True  #240 (line in Coconut source)
            if _coconut_match_check_0:  #240 (line in Coconut source)
                x = _coconut_match_set_name_x  #240 (line in Coconut source)
                y = _coconut_match_set_name_y  #240 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #240 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #240 (line in Coconut source)

                return Location(noCommas((location(x), location(y))).unValue)  #240 (line in Coconut source)

        if not _coconut_match_check_0:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #241 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #241 (line in Coconut source)
                if not _coconut_match_kwargs:  #241 (line in Coconut source)
                    _coconut_match_check_0 = True  #241 (line in Coconut source)
            if _coconut_match_check_0:  #241 (line in Coconut source)
                x = _coconut_match_set_name_x  #241 (line in Coconut source)

                return Location(value(_length(x)).unValue)  #241 (line in Coconut source)



        if _coconut_match_check_0 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def location', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)




__all__ = [  #244 (line in Coconut source)
    "backgroundColor",  #245 (line in Coconut source)
    "backgroundPosition",  #246 (line in Coconut source)
    "backgroundPositions",  #247 (line in Coconut source)
    "cover",  #248 (line in Coconut source)
    "backgroundSize",  #249 (line in Coconut source)
    "backgroundSizes",  #250 (line in Coconut source)
    "repeat",  #251 (line in Coconut source)
    "space",  #252 (line in Coconut source)
    "round",  #253 (line in Coconut source)
    "noRepeat",  #254 (line in Coconut source)
    "backgroundRepeat",  #255 (line in Coconut source)
    "backgroundRepeats",  #256 (line in Coconut source)
    "backgroundImage",  #257 (line in Coconut source)
    "backgroundImages",  #258 (line in Coconut source)
    "backgroundOrigin",  #259 (line in Coconut source)
    "backgroundOrigins",  #260 (line in Coconut source)
    "backgroundClip",  #261 (line in Coconut source)
    "backgroundClips",  #262 (line in Coconut source)
    "attachFixed",  #263 (line in Coconut source)
    "attachScroll",  #264 (line in Coconut source)
    "backgroundAttachment",  #265 (line in Coconut source)
    "backgroundAttachments",  #266 (line in Coconut source)
    "sideTop",  #267 (line in Coconut source)
    "sideLeft",  #268 (line in Coconut source)
    "sideRight",  #269 (line in Coconut source)
    "sideBottom",  #270 (line in Coconut source)
    "sideCenter",  #271 (line in Coconut source)
    "sideMiddle",  #272 (line in Coconut source)
    "background",  #273 (line in Coconut source)
    "repeatX",  #274 (line in Coconut source)
    "repeatY",  #275 (line in Coconut source)
    "BackgroundPosition",  #276 (line in Coconut source)
    "BackgroundSize",  #277 (line in Coconut source)
    "BackgroundRepeat",  #278 (line in Coconut source)
    "BackgroundImage",  #279 (line in Coconut source)
    "BackgroundOrigin",  #280 (line in Coconut source)
    "BackgroundClip",  #281 (line in Coconut source)
    "BackgroundAttachment",  #282 (line in Coconut source)
    "Side",  #283 (line in Coconut source)
    "Direction",  #284 (line in Coconut source)
    "Location",  #285 (line in Coconut source)
    "placed",  #286 (line in Coconut source)
    "positioned",  #287 (line in Coconut source)
    "by",  #288 (line in Coconut source)
    "xyRepeat",  #289 (line in Coconut source)
    "url",  #290 (line in Coconut source)
    "origin",  #291 (line in Coconut source)
    "boxClip",  #292 (line in Coconut source)
    "straight",  #293 (line in Coconut source)
    "angular",  #294 (line in Coconut source)
    "location"]  #295 (line in Coconut source)
