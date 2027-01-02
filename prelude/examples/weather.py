#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f11885c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/weather.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A command that draws a CSV file of the weather: each day's temperatures, with
how warm its week was, above how much rain there was.

    python -m prelude.examples.weather weather.csv -o weather.svg

The file has the columns day (2025-03-01), low, high, and rain.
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



from datetime import date  #10 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U2a_U3e  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #13 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #13 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #14 (line in Coconut source)
import prelude.Data.ByteString as B  #15 (line in Coconut source)
import prelude.Data.Csv as C  #16 (line in Coconut source)
from prelude.Data.Colour import withOpacity  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import BarsFixGap  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import FillStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import Layout  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import LayoutAxis  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotBars  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotFillBetween  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import PlotLines  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import StackedLayouts  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import defaultColorSeq  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import solidFillStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart import solidLine  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Diagrams import FileOptions  #31 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Diagrams import toFile  #31 (line in Coconut source)
from prelude.Options.Applicative import Parser  #32 (line in Coconut source)
from prelude.Options.Applicative import execParser  #32 (line in Coconut source)
from prelude.Options.Applicative import fullDesc  #32 (line in Coconut source)
from prelude.Options.Applicative import helper  #32 (line in Coconut source)
from prelude.Options.Applicative import info  #32 (line in Coconut source)
from prelude.Options.Applicative import long  #32 (line in Coconut source)
from prelude.Options.Applicative import metavar  #32 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #32 (line in Coconut source)
from prelude.Options.Applicative import short  #32 (line in Coconut source)
from prelude.Options.Applicative import showDefault  #32 (line in Coconut source)
from prelude.Options.Applicative import strArgument  #32 (line in Coconut source)
from prelude.Options.Applicative import strOption  #32 (line in Coconut source)
from prelude.Options.Applicative import value  #32 (line in Coconut source)
from prelude.Statistics.Sample import mean  #47 (line in Coconut source)
from prelude.System.Exit import die  #48 (line in Coconut source)


class Weather(_coconut.NamedTuple("Weather", [("day", 'str'), ("low", 'float'), ("high", 'float'), ("rain", 'float')])):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('day', 'low', 'high', 'rain')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        day: str  #51 (line in Coconut source)
        low: float  #51 (line in Coconut source)
        high: float  #51 (line in Coconut source)
        rain: float  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (day, low, high, rain,) = _coconut.data_field_getters(4)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    @property  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def date(self) -> date:  #53 (line in Coconut source)
        return _coconut_tail_call_of(date.fromisoformat)(self.day)  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('day', 'low', 'high', 'rain'))  #53 (line in Coconut source)

class Options(_coconut.NamedTuple("Options", [("file", 'str'), ("output", 'str')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('file', 'output')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        file: str  #56 (line in Coconut source)
        output: str  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (file, output,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('file', 'output'))  #56 (line in Coconut source)


options: Parser = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(Options), strArgument(metavar("FILE"))), strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #59 (line in Coconut source)
    long("output"),  #60 (line in Coconut source)
    short("o")),  #61 (line in Coconut source)
    metavar("FILE")),  #62 (line in Coconut source)
    value("weather.svg")),  #63 (line in Coconut source)
    showDefault)))  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)

warm, wet = _coconut_iter_getitem(defaultColorSeq, 1), _coconut_iter_getitem(defaultColorSeq, 0)  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def weekly(days: _coconut.typing.Sequence[Weather]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[date, float])]:  #70 (line in Coconut source)
    """The mean temperature of the week around each day that has one."""  #71 (line in Coconut source)
    return _coconut_tail_call_of((list))(  #72 (line in Coconut source)
        (map)(lambda week: (week[3].date, mean([(d.low + d.high) / 2 for d in week])),  #74 (line in Coconut source)
        windowsof(7, days)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekly)  #70 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def temperatures(days: _coconut.typing.Sequence[Weather]) -> Layout[date, float]:  #79 (line in Coconut source)
    return _coconut_tail_call_of(Layout)(  #79 (line in Coconut source)
        "Temperature",  #80 (line in Coconut source)
        y_axis=LayoutAxis("°C"),  #81 (line in Coconut source)
        plots=[  #82 (line in Coconut source)
            PlotFillBetween(  #83 (line in Coconut source)
                "each day",  #84 (line in Coconut source)
                [(d.date, (d.low, d.high)) for d in days],  #85 (line in Coconut source)
                solidFillStyle(withOpacity(warm, 0.25))),  #86 (line in Coconut source)
            PlotLines("mean of the week", [weekly(days),], solidLine(2, warm))])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(temperatures)  #79 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def rain(days: _coconut.typing.Sequence[Weather]) -> Layout[date, float]:  #93 (line in Coconut source)
    return _coconut_tail_call_of(Layout)(  #93 (line in Coconut source)
        "Rain",  #94 (line in Coconut source)
        y_axis=LayoutAxis("mm"),  #95 (line in Coconut source)
        plots=[  #96 (line in Coconut source)
            PlotBars(  #97 (line in Coconut source)
                ["rain",],  #98 (line in Coconut source)
                [(d.date, [d.rain,]) for d in days],  #99 (line in Coconut source)
                item_styles=[(FillStyle(wet), nothing),],  #100 (line in Coconut source)
                spacing=BarsFixGap(2, 1)),],  #101 (line in Coconut source)
        legend=nothing)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rain)  #93 (line in Coconut source)


@do  #108 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
async def weather(opts: Options) -> IO[Unit]:  #109 (line in Coconut source)
    contents = await B.readFile(opts.file)  #110 (line in Coconut source)
    _coconut_case_match_to_0 = C.decodeByName(Weather, contents)  #111 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #112 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #112 (line in Coconut source)
        err = _coconut.unmatched  #112 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #112 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #112 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #112 (line in Coconut source)
            _coconut_case_match_check_0 = True  #112 (line in Coconut source)
    if _coconut_case_match_check_0:  #112 (line in Coconut source)
        err = _coconut_match_set_name_err  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
        return die(f"{opts.file}: {err}")  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
            _coconut_match_set_name_days = _coconut.unmatched  #114 (line in Coconut source)
            days = _coconut.unmatched  #114 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #114 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #114 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #114 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #114 (line in Coconut source)
                    _coconut_match_set_name_days = _coconut_match_temp_2[1]  #114 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #114 (line in Coconut source)
        if _coconut_case_match_check_0:  #114 (line in Coconut source)
            days = _coconut_match_set_name_days  #114 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #114 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, days))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
            return toFile(  #115 (line in Coconut source)
                FileOptions(),  #116 (line in Coconut source)
                opts.output,  #117 (line in Coconut source)
                StackedLayouts([temperatures(days), rain(days)], compress_legend=False))  #118 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #111 (line in Coconut source)
                _coconut.match_already_handled()  #111 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #111 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #111 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #111 (line in Coconut source)
                    _coconut.match_already_handled()  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #111 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #111 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #111 (line in Coconut source)


main: IO[Unit] = (_coconut_op_U3e_U3e_U3e_U3d)(execParser(  #122 (line in Coconut source)
    info((_coconut_op_U3c_U2a_U2a_U3e)(options, helper), (_coconut_op_U3c_U3e)(fullDesc, progDesc("Draws the weather")))),  #123 (line in Coconut source)
    weather)  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


if __name__ == "__main__":  #127 (line in Coconut source)
    unsafePerformIO(main)  #128 (line in Coconut source)
