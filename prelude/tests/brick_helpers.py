#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x108c30e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/brick_helpers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Helpers for the tests of Brick's applications."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Brick import App  #9 (line in Coconut source)
from prelude.Brick import Widget  #9 (line in Coconut source)
from prelude.Brick import customMainWithVty  #9 (line in Coconut source)
from prelude.Brick import renderWidget  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newTChanIO  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import writeTChan  #10 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #11 (line in Coconut source)
from prelude.Graphics.Vty import EvKey  #12 (line in Coconut source)
from prelude.Graphics.Vty import Event  #12 (line in Coconut source)
from prelude.Graphics.Vty import Input  #12 (line in Coconut source)
from prelude.Graphics.Vty import InputEvent  #12 (line in Coconut source)
from prelude.Graphics.Vty import KChar  #12 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #12 (line in Coconut source)
from prelude.Graphics.Vty import Picture  #12 (line in Coconut source)
from prelude.Graphics.Vty import Vty  #12 (line in Coconut source)
from prelude.Graphics.Vty import mkVtyFromPair  #12 (line in Coconut source)
from prelude.Graphics.Vty.Output.Mock import mockTerminal  #23 (line in Coconut source)
from prelude.Graphics.Vty.PictureToSpans import displayOpsForPic  #24 (line in Coconut source)
from prelude.Graphics.Vty.Span import Skip  #25 (line in Coconut source)
from prelude.Graphics.Vty.Span import TextSpan  #25 (line in Coconut source)


def _lines(picture: Picture, width: int, height: int) -> T.List[str]:  #28 (line in Coconut source)
    """What's on each line, without the spaces at its end."""  #29 (line in Coconut source)

    def shown(op: T.Any) -> str:  #31 (line in Coconut source)
        _coconut_case_match_to_0 = op  #32 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        if TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #33 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #33 (line in Coconut source)
            text = _coconut_sentinel  #33 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TextSpan):  #33 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #33 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #33 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_0[3]  #33 (line in Coconut source)
                _coconut_case_match_check_0 = True  #33 (line in Coconut source)
        if _coconut_case_match_check_0:  #33 (line in Coconut source)
            text = _coconut_match_set_name_text  #33 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #33 (line in Coconut source)
            return text  #33 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #34 (line in Coconut source)
                n = _coconut_sentinel  #34 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Skip):  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #34 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[0]  #34 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_case_match_check_0:  #34 (line in Coconut source)
                n = _coconut_match_set_name_n  #34 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
                return "." * n  #34 (line in Coconut source)
        return ""  #35 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"T": lambda: T, "str": lambda: str})  #31 (line in Coconut source)


    return [  #37 (line in Coconut source)
        "".join(map(shown, row)).rstrip()  #38 (line in Coconut source)
        for row in displayOpsForPic(picture, (width, height))]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #28 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def drawn(width: int, height: int, *layers: Widget[T.Any]) -> T.List[str]:  #43 (line in Coconut source)
    return _coconut_tail_call_of(_lines)(renderWidget(nothing, layers, (width, height)), width, height)  #44 (line in Coconut source)


# Whole applications, on a terminal that only remembers what was written:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #43 (line in Coconut source)


def _put(channel: T.Any, event: Event) -> T.Any:  #50 (line in Coconut source)
    return consume([unIO(atomically(writeTChan(channel, InputEvent(event)))),])  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #50 (line in Coconut source)


@do  #54 (line in Coconut source)
async def with_events(size: (_coconut.typing.Tuple[int, int]), events: _coconut.typing.Iterable[Event]) -> IO[Vty]:  #55 (line in Coconut source)
    channel = await newTChanIO  #56 (line in Coconut source)
    await IO(lambda: consume(map(_coconut_partial(_put, channel), events)))  #57 (line in Coconut source)
    _written, output = await mockTerminal(size)  #58 (line in Coconut source)
    nothing_to_do: IO[Unit] = IO(lambda: ())  #59 (line in Coconut source)
    return mkVtyFromPair(  #60 (line in Coconut source)
        Input(channel, nothing_to_do, nothing_to_do, const(nothing_to_do)), output)  #61 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_events)  #54 (line in Coconut source)


def run_app(  #65 (line in Coconut source)
    app: App[T.Any, T.Any, T.Any],  #66 (line in Coconut source)
    state: T.Any,  #67 (line in Coconut source)
    events: _coconut.typing.Iterable[Event],  #68 (line in Coconut source)
    size: (_coconut.typing.Tuple[int, int])=(40, 12)  #69 (line in Coconut source)
    ) -> T.Any:  #70 (line in Coconut source)
    """The state after these events; escape ends an application, so it's added to them."""  #71 (line in Coconut source)
    vty = unIO(with_events(size, [*events, key(KEsc())]))  #72 (line in Coconut source)
    final, _last = unIO(customMainWithVty(vty, pure(vty), nothing, app, state))  #73 (line in Coconut source)
    return final  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_app)  #65 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def key(k: T.Any, *modifiers: T.Any) -> Event:  #77 (line in Coconut source)
    return _coconut_tail_call_of(EvKey)(  #77 (line in Coconut source)
        KChar(k) if (isinstance)(k, str) else k, modifiers)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(key)  #77 (line in Coconut source)


def typed(text: str) -> T.List[Event]:  #82 (line in Coconut source)
    return [key(c) for c in text]  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typed)  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def press(  #85 (line in Coconut source)
    app: App[T.Any, T.Any, T.Any],  #86 (line in Coconut source)
    state: T.Any,  #87 (line in Coconut source)
    *keys: T.Any,  #88 (line in Coconut source)
    size: (_coconut.typing.Tuple[int, int])=(60, 20)  #89 (line in Coconut source)
    ) -> T.Any:  #90 (line in Coconut source)
    """The state after these keys, or characters."""  #91 (line in Coconut source)
    return _coconut_tail_call_of(run_app)(app, state, [k if (isinstance)(k, EvKey) else key(k) for k in keys], size)  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(press)  #85 (line in Coconut source)
