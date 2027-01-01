#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6f5582f

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Data/Duration.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Duration (the human-readable-duration package): seconds, as people say them.

    humanReadableDuration(1002012.002) == "11 days 14 hours 20 min 12s 2ms"
    humanReadableDuration(4 * hour + 2 * minute) == "4 hours 2 min"
    approximativeDuration(1002012.002) == "11 days"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Data.Fixed import Micro  #11 (line in Coconut source)
from prelude.Data.Fixed import div_  #11 (line in Coconut source)
from prelude.Data.Fixed import mod_  #11 (line in Coconut source)


#: type Seconds = Micro
Seconds = Micro  #15 (line in Coconut source)

if TYPE_CHECKING:  #17 (line in Coconut source)
    _Real = _coconut.TypeAliasType("_Real", '_coconut.typing.Union[Micro, float]')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _Real = _coconut_type_alias('_Real', '_coconut.typing.Union[Micro, float]', _coconut.globals())  #17 (line in Coconut source)


#: ms :: Seconds
ms: Micro = Micro("0.001")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)

#: oneSecond :: Seconds
oneSecond: Micro = Micro(1)  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)

#: minute :: Seconds
minute: Micro = Micro(60)  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)

#: hour :: Seconds
hour: Micro = Micro(60 * 60)  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)

#: day :: Seconds
day: Micro = Micro(24 * 60 * 60)  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)

#: year :: Seconds
#: -- 365 days
year: Micro = Micro(365 * 24 * 60 * 60)  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

# what a number of each is called, and of one of them
_UNITS: _coconut.typing.Sequence[(_coconut.typing.Tuple[Micro, str, str])] = [  #39 (line in Coconut source)
    (year, " years", " year"),  #40 (line in Coconut source)
    (day, " days", " day"),  #41 (line in Coconut source)
    (hour, " hours", " hour"),  #42 (line in Coconut source)
    (minute, " min", " min"),  #43 (line in Coconut source)
    (oneSecond, "s", "s"),  #44 (line in Coconut source)
    (ms, "ms", "ms")]  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


def _parts(n: _Real) -> T.List[str]:  #49 (line in Coconut source)
    """How many of each unit there are, without those that there are none of."""  #50 (line in Coconut source)
    rests = [Micro(max(n, 0)), *(mod_(Micro(max(n, 0)), unit) for unit, _, _ in _UNITS)]  #51 (line in Coconut source)
    return [  #52 (line in Coconut source)
        str(many_of) + (one if many_of == 1 else many)  #53 (line in Coconut source)
        for rest, (unit, many, one) in zip(rests, _UNITS)  #54 (line in Coconut source)
        for many_of in [div_(rest, unit),]  #55 (line in Coconut source)
        if many_of]  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #49 (line in Coconut source)


def humanReadableDuration(n: _Real) -> str:  #60 (line in Coconut source)
    """
    humanReadableDuration :: Seconds -> String
    -- nothing at all if it's less than a millisecond
    """  #64 (line in Coconut source)
    return " ".join(_parts(n))  #65 (line in Coconut source)


#: humanReadableDuration' :: Real a => a -> String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(humanReadableDuration)  #60 (line in Coconut source)


humanReadableDuration_ = humanReadableDuration  #69 (line in Coconut source)


def approximativeDuration(n: _Real) -> str:  #72 (line in Coconut source)
    """approximativeDuration :: Seconds -> String -- only the largest unit"""  #73 (line in Coconut source)
    return (_parts(n) or ["0ms",])[0]  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approximativeDuration)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def getMs(n: _Real) -> int:  #77 (line in Coconut source)
    """getMs :: Seconds -> Integer"""  #78 (line in Coconut source)
    return _coconut_tail_call_of(div_)(Micro(n), ms)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMs)  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def getSeconds(n: _Real) -> int:  #82 (line in Coconut source)
    """getSeconds :: Seconds -> Integer"""  #83 (line in Coconut source)
    return _coconut_tail_call_of(div_)(Micro(n), oneSecond)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSeconds)  #82 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def getMinutes(n: _Real) -> int:  #87 (line in Coconut source)
    """getMinutes :: Seconds -> Integer"""  #88 (line in Coconut source)
    return _coconut_tail_call_of(div_)(Micro(n), minute)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMinutes)  #87 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def getHours(n: _Real) -> int:  #92 (line in Coconut source)
    """getHours :: Seconds -> Integer"""  #93 (line in Coconut source)
    return _coconut_tail_call_of(div_)(Micro(n), hour)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHours)  #92 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def getDays(n: _Real) -> int:  #97 (line in Coconut source)
    """getDays :: Seconds -> Integer"""  #98 (line in Coconut source)
    return _coconut_tail_call_of(div_)(Micro(n), day)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDays)  #97 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def getYears(n: _Real) -> int:  #102 (line in Coconut source)
    """getYears :: Seconds -> Integer"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(div_)(Micro(n), year)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getYears)  #102 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "humanReadableDuration",  #108 (line in Coconut source)
    "humanReadableDuration_",  #109 (line in Coconut source)
    "approximativeDuration",  #110 (line in Coconut source)
    "Seconds",  #111 (line in Coconut source)
    "ms",  #112 (line in Coconut source)
    "oneSecond",  #113 (line in Coconut source)
    "minute",  #114 (line in Coconut source)
    "hour",  #115 (line in Coconut source)
    "day",  #116 (line in Coconut source)
    "year",  #117 (line in Coconut source)
    "getMs",  #118 (line in Coconut source)
    "getSeconds",  #119 (line in Coconut source)
    "getMinutes",  #120 (line in Coconut source)
    "getHours",  #121 (line in Coconut source)
    "getDays",  #122 (line in Coconut source)
    "getYears"]  #123 (line in Coconut source)
