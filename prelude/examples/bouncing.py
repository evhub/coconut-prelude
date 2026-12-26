#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa7d0088c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/examples/bouncing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Balls that bounce in a box, as an animated GIF: what they do is a signal
function, whose outputs are drawn.

    python -m prelude.examples.bouncing balls.gif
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



_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA  #8 (line in Coconut source)
from prelude import *  # NOQA  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #8 (line in Coconut source)
from prelude.Codec.Picture import generateImage  #9 (line in Coconut source)
from prelude.Codec.Picture import Image  #9 (line in Coconut source)
from prelude.Codec.Picture import LoopingForever  #9 (line in Coconut source)
from prelude.Codec.Picture import PixelRGB8  #9 (line in Coconut source)
from prelude.Codec.Picture import writeGifAnimation  #9 (line in Coconut source)
from prelude.FRP.Yampa import constant  #16 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #16 (line in Coconut source)
from prelude.FRP.Yampa import edge  #16 (line in Coconut source)
from prelude.FRP.Yampa import embed  #16 (line in Coconut source)
from prelude.FRP.Yampa import integral  #16 (line in Coconut source)
from prelude.FRP.Yampa import proc  #16 (line in Coconut source)
from prelude.FRP.Yampa import SF  #16 (line in Coconut source)
from prelude.FRP.Yampa import switch  #16 (line in Coconut source)
from prelude.FRP.Yampa import tagWith  #16 (line in Coconut source)
from prelude.System.Environment import getArgs  #27 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    Point = _coconut.TypeAliasType("Point", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Point = _coconut_type_alias('Point', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #29 (line in Coconut source)


# (in meters and seconds)
GRAVITY = -9.8  #32 (line in Coconut source)
WIDTH, HEIGHT = 4.0, 3.0  #33 (line in Coconut source)
RADIUS = 0.2  #34 (line in Coconut source)

COLORS = [PixelRGB8(225, 87, 89), PixelRGB8(78, 121, 167), PixelRGB8(242, 142, 43)]  #36 (line in Coconut source)
SKY, SHADOW = PixelRGB8(245, 247, 250), PixelRGB8(205, 210, 218)  #37 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def bouncing(height: float, speed: float) -> SF[(_coconut.typing.Tuple[()]), float]:  #40 (line in Coconut source)
    """How high a ball is, which loses some of its speed each time that it lands."""  #41 (line in Coconut source)
    # (from its energy, which is exact, since the ground is between two of the moments)
    rebound = 0.8 * sqrt(speed**2 - 2 * GRAVITY * height)  #43 (line in Coconut source)

    @proc  #45 (line in Coconut source)
    async def falling(_: (_coconut.typing.Tuple[()])):  #46 (line in Coconut source)
        new_speed = speed + await integral(GRAVITY)  #47 (line in Coconut source)
        new_height = height + await integral(new_speed)  #48 (line in Coconut source)
        landed = await edge(new_height <= 0 and new_speed < 0)  #49 (line in Coconut source)
        return (max(0.0, new_height), landed)  #50 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(falling, None, lambda: {"_coconut": lambda: _coconut})  #45 (line in Coconut source)


    return _coconut_tail_call_of(switch)(  #52 (line in Coconut source)
        falling, lambda _: bouncing(0.0, rebound) if rebound > 0.3 else constant(0.0))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bouncing)  #40 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def crossing(place: float, speed: float) -> SF[(_coconut.typing.Tuple[()]), float]:  #57 (line in Coconut source)
    """How far along a ball is, which turns around at the walls."""  #58 (line in Coconut source)

    @proc  #60 (line in Coconut source)
    async def moving(_: (_coconut.typing.Tuple[()])):  #61 (line in Coconut source)
        new_place = place + await integral(speed)  #62 (line in Coconut source)
        hit = await edge(not 0 <= new_place <= WIDTH - 2 * RADIUS)  #63 (line in Coconut source)
        return (min(max(0, new_place), WIDTH - 2 * RADIUS), (tagWith)(new_place, hit))  #64 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(moving, None, lambda: {"_coconut": lambda: _coconut})  #60 (line in Coconut source)


    return _coconut_tail_call_of(switch)(moving, lambda at: crossing(min(max(0, at), WIDTH - 2 * RADIUS), -speed))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crossing)  #57 (line in Coconut source)


@proc  #69 (line in Coconut source)
async def balls(_: (_coconut.typing.Tuple[()])) -> _coconut.typing.Sequence[Point]:  #70 (line in Coconut source)
    return [  #71 (line in Coconut source)
        (await crossing(0.2, 1.1)(()), await bouncing(2.4, 0)(())),  #72 (line in Coconut source)
        (await crossing(2.0, -1.7)(()), await bouncing(1.2, 2.5)(())),  #73 (line in Coconut source)
        (await crossing(3.0, 0.6)(()), await bouncing(0.3, 5)(()))]  #74 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(balls)  #69 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def drawn(scale: int, places: _coconut.typing.Sequence[Point]) -> Image[PixelRGB8]:  #78 (line in Coconut source)
    """The box from the front, with that many pixels for each meter."""  #79 (line in Coconut source)

    def pixel(i: int, j: int) -> PixelRGB8:  #81 (line in Coconut source)
        x, y = (i + 0.5) / scale - RADIUS, HEIGHT - (j + 0.5) / scale - RADIUS  #82 (line in Coconut source)
        for_ball = [  #83 (line in Coconut source)
            color  #84 (line in Coconut source)
            for color, (at, height) in zip(COLORS, places)  #85 (line in Coconut source)
            if (x - at)**2 + (y - height)**2 < RADIUS**2]  #86 (line in Coconut source)
        # (a shadow gets smaller as its ball goes up)
        is_shaded = y < 0.04 - RADIUS and any(  #89 (line in Coconut source)
            (abs(x - at) < RADIUS * (1.2 - height / HEIGHT) for at, height in places))  #90 (line in Coconut source)
        return for_ball[0] if for_ball else SHADOW if is_shaded else SKY  #92 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pixel, None, lambda: {"int": lambda: int, "PixelRGB8": lambda: PixelRGB8})  #81 (line in Coconut source)


    return _coconut_tail_call_of(generateImage)(pixel, int(WIDTH * scale), int(HEIGHT * scale))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #78 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def frames(seconds: float, scale: int) -> _coconut.typing.Iterable[Image[PixelRGB8]]:  #97 (line in Coconut source)
    """25 pictures for each second."""  #98 (line in Coconut source)
    return _coconut_tail_call_of((map))(_coconut_partial(drawn, scale), embed(balls, deltaEncode(1 / 25, [(),] * int(seconds * 25))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frames)  #97 (line in Coconut source)


@do  #102 (line in Coconut source)
async def main() -> IO[Unit]:  #103 (line in Coconut source)
    args = await getArgs  #104 (line in Coconut source)
    path = args[0] if args else "balls.gif"  #105 (line in Coconut source)
    _coconut_case_match_to_0 = writeGifAnimation(path, 4, LoopingForever(), (list)(frames(6, 30)))  #106 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #107 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #107 (line in Coconut source)
        problem = _coconut_sentinel  #107 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #107 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #107 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_0[0]  #107 (line in Coconut source)
            _coconut_case_match_check_0 = True  #107 (line in Coconut source)
    if _coconut_case_match_check_0:  #107 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
        return putStrLn(problem)  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
            _coconut_match_set_name_write = _coconut_sentinel  #109 (line in Coconut source)
            write = _coconut_sentinel  #109 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #109 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_match_temp_1[0]  #109 (line in Coconut source)
                _coconut_case_match_check_0 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_0:  #109 (line in Coconut source)
            write = _coconut_match_set_name_write  #109 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
            await write  #110 (line in Coconut source)
            return putStrLn(f"Wrote {path}")  #111 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #106 (line in Coconut source)
                _coconut.match_already_handled()  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #106 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(main)  #102 (line in Coconut source)


if __name__ == "__main__":  #114 (line in Coconut source)
    (unIO)(main())  #115 (line in Coconut source)
