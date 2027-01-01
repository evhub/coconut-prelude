#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7795a760

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/tests/test_threepenny.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Graphics.UI.Threepenny, Foreign.JavaScript, Foreign.RemotePtr, and Reactive.Threepenny."""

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



import gc  #3 (line in Coconut source)
import json  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import urllib.error  #6 (line in Coconut source)
import urllib.request  #7 (line in Coconut source)

import prelude.Graphics.UI.Threepenny as UI  #9 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.SVG as SVG  #10 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.SVG.Attributes as A  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import isEmptyMVar  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #15 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #16 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #17 (line in Coconut source)
from prelude.Data.IORef import IORef  #18 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #18 (line in Coconut source)
from prelude.Data.IORef import newIORef  #18 (line in Coconut source)
from prelude.Data.IORef import readIORef  #18 (line in Coconut source)
from prelude.examples import people  #19 (line in Coconut source)
from prelude.Foreign.JavaScript import ffi  #20 (line in Coconut source)
from prelude.Foreign.JavaScript import JavaScriptException  #20 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import convertArguments  #21 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import toCode  #21 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import wrapCode  #21 (line in Coconut source)
from prelude.Foreign.JavaScript.Resources import jsDriverCode  #22 (line in Coconut source)
from prelude.Foreign.RemotePtr import addFinalizer  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import addReachable  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import clearReachable  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import destroy  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import lookup  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import newCoupon  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import newRemotePtr  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import newVendor  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import withRemotePtr  #23 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import accumB  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import accumE  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import apply  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Behavior  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import callFunction  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import concatenate  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import currentValue  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import disconnect  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Event  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import ffiExport  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import filterApply  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import filterE  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import filterJust  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import getBody  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import getElementById  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import getElementsByClassName  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import getElementsByTagName  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import grid  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import laterB  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import laterE  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import liftIO  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import liftIOLater  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import loadDirectory  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import loadFile  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import mapAccum  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import never  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import newEvent  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import on  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import onChange  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import onEvent  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import _coconut_op_U2b_U3e  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import _coconut_op_U3c_U40  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import _coconut_op_U3c_U40_U3e  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import _coconut_op_U7c_U2e  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import register  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import runFunction  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import set  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import sink  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import split  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import stepper  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import string  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import style  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import text  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import tidings  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import title  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import unions  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import unionWith  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import value  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import whenE  #34 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Window  #34 (line in Coconut source)
from prelude.Network.WebSockets import HandshakeException  #86 (line in Coconut source)
from prelude.tests.helpers import raised  #87 (line in Coconut source)
from prelude.tests.threepenny_helpers import Fake  #88 (line in Coconut source)
from prelude.tests.threepenny_helpers import Page  #88 (line in Coconut source)
from prelude.tests.threepenny_helpers import quiet  #88 (line in Coconut source)
from prelude.tests.threepenny_helpers import with_client  #88 (line in Coconut source)
from prelude.tests.threepenny_helpers import with_page  #88 (line in Coconut source)
from prelude.tests.threepenny_helpers import with_server  #88 (line in Coconut source)


# Events and behaviors:


def _watched(event: Event[T.Any]) -> T.List[T.Any]:  #101 (line in Coconut source)
    """A list that everything that happens is added to."""  #102 (line in Coconut source)
    seen: T.List[T.Any] = []  #103 (line in Coconut source)
    unIO(register(event, lambda x: IO(lambda: seen.append(x))))  #104 (line in Coconut source)
    return seen  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watched)  #101 (line in Coconut source)


def _event() -> (_coconut.typing.Tuple[Event[T.Any], _coconut.typing.Callable[[T.Any], None]]):  #108 (line in Coconut source)
    event, fire = unIO(newEvent)  #109 (line in Coconut source)
    return event, lambda x: unIO(fire(x))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_event)  #108 (line in Coconut source)


def test_events() -> None:  #113 (line in Coconut source)
    event, fire = _event()  #114 (line in Coconut source)
    all_of_them = [  #115 (line in Coconut source)
        _watched(event.__fmap__((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))),  #116 (line in Coconut source)
        _watched(filterE((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), event)),  #117 (line in Coconut source)
        _watched(unionWith((_coconut.operator.add), event, event.__fmap__((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))),  #118 (line in Coconut source)
        _watched(unionWith((_coconut.operator.add), filterE((_coconut_complex_partial(_coconut.operator.gt, {1: 2}, 2, ())), event), event.__fmap__((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))),  #119 (line in Coconut source)
        _watched(unions([event, never, filterE((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), event), event.__fmap__(str)])),  #120 (line in Coconut source)
        _watched(filterJust(event.__fmap__(lambda x: Just(x) if x != 2 else nothing))),  #121 (line in Coconut source)
        _watched(laterE(lambda: event))]  #122 (line in Coconut source)
    consume(map(fire, [1, 2, 3]))  #124 (line in Coconut source)
    assert all_of_them == [  #125 (line in Coconut source)
        [2, 4, 6],  #126 (line in Coconut source)
        [2, 3],  #127 (line in Coconut source)
        [11, 22, 33],  #128 (line in Coconut source)
        [10, 20, 33],  #129 (line in Coconut source)
        [[1, "1"], [2, 2, "2"], [3, 3, "3"]],  #130 (line in Coconut source)
        [1, 3],  #131 (line in Coconut source)
        [1, 2, 3]]  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_events)  #113 (line in Coconut source)


def test_unregistering() -> None:  #136 (line in Coconut source)
    event, fire = _event()  #137 (line in Coconut source)
    seen: T.List[int] = []  #138 (line in Coconut source)
    stop = unIO(register(event, lambda x: IO(lambda: seen.append(x))))  #139 (line in Coconut source)
    fire(1)  #140 (line in Coconut source)
    unIO(stop)  #141 (line in Coconut source)
    fire(2)  #142 (line in Coconut source)
    assert seen == [1,]  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unregistering)  #136 (line in Coconut source)


def test_behaviors_change_after_events() -> None:  #146 (line in Coconut source)
    event, fire = _event()  #147 (line in Coconut source)
    total = unIO(accumB(0, event.__fmap__(lambda x: (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))))  #148 (line in Coconut source)
    before = _watched((_coconut_op_U3c_U40)(total, event))  #149 (line in Coconut source)
    both = _watched((_coconut_op_U3c_U40_U3e)(total.__fmap__(lambda x: (lambda y: (x, y))), event))  #150 (line in Coconut source)
    # (a watcher that was added before the behavior was made, too)
    changes: T.List[int] = []  #152 (line in Coconut source)
    unIO(onChange(total, lambda x: IO(lambda: changes.append(x))))  #153 (line in Coconut source)
    consume(map(fire, [1, 2, 3]))  #154 (line in Coconut source)
    assert before == [0, 1, 3]  #155 (line in Coconut source)
    assert both == [(0, 1), (1, 2), (3, 3)]  #156 (line in Coconut source)
    assert changes == [1, 3, 6]  #157 (line in Coconut source)
    assert unIO(currentValue(total)) == 6  #158 (line in Coconut source)
    added = total.__fmap__(lambda x: (lambda y: x - y)).__ap__(Behavior.__pure__(1))  #159 (line in Coconut source)
    assert unIO(currentValue(added)) == 5  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_behaviors_change_after_events)  #146 (line in Coconut source)


def test_each_event_once() -> None:  #163 (line in Coconut source)
    event, fire = _event()  #164 (line in Coconut source)
    calls: T.List[int] = []  #165 (line in Coconut source)
    doubled = event.__fmap__(lambda x: (calls.append(x), x * 2)[1])  #166 (line in Coconut source)
    seen = _watched(unionWith((_coconut.operator.add), doubled, doubled))  #167 (line in Coconut source)
    also = _watched(doubled)  #168 (line in Coconut source)
    fire(1)  #169 (line in Coconut source)
    assert (seen, also, calls) == ([4,], [2,], [1,])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_each_event_once)  #163 (line in Coconut source)


def test_accumulating() -> None:  #173 (line in Coconut source)
    event, fire = _event()  #174 (line in Coconut source)
    sums = _watched(unIO(accumE(1, event.__fmap__(lambda x: (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ()))))))  #175 (line in Coconut source)
    outputs, state = unIO(mapAccum(0, event.__fmap__(lambda x: (lambda n: (f"{n}:{x}", n + 1)))))  #176 (line in Coconut source)
    labels = _watched(outputs)  #177 (line in Coconut source)
    consume(map(fire, [2, 3]))  #178 (line in Coconut source)
    assert (sums, labels, unIO(currentValue(state))) == ([2, 6], ["0:2", "1:3"], 2)  #179 (line in Coconut source)
    assert concatenate([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))])(5) == 11  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_accumulating)  #173 (line in Coconut source)


def test_filters() -> None:  #183 (line in Coconut source)
    event, fire = _event()  #184 (line in Coconut source)
    switch, turn = _event()  #185 (line in Coconut source)
    is_on: Behavior[bool] = unIO(stepper(False, switch))  #186 (line in Coconut source)
    limit = unIO(stepper(2, event))  #187 (line in Coconut source)
    seen = [  #188 (line in Coconut source)
        _watched(whenE(is_on, event)),  #189 (line in Coconut source)
        _watched(filterApply(limit.__fmap__(lambda n: (lambda x: x > n)), event)),  #190 (line in Coconut source)
        _watched(apply(limit.__fmap__(lambda n: (_coconut_complex_partial(_coconut_minus, {1: n}, 2, ()))), event))]  #191 (line in Coconut source)
    fire(5)  #193 (line in Coconut source)
    turn(True)  #194 (line in Coconut source)
    fire(4)  #195 (line in Coconut source)
    turn(False)  #196 (line in Coconut source)
    fire(6)  #197 (line in Coconut source)
    assert seen == [[4,], [5, 6], [3, -1, 2]]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filters)  #183 (line in Coconut source)


def test_split() -> None:  #201 (line in Coconut source)
    event, fire = _event()  #202 (line in Coconut source)
    lefts, rights = split(event)  #203 (line in Coconut source)
    seen = [_watched(lefts), _watched(rights)]  #204 (line in Coconut source)
    consume(map(fire, [Left(1), Right("a"), Left(2)]))  #205 (line in Coconut source)
    assert seen == [[1, 2], ["a",]]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_split)  #201 (line in Coconut source)


def test_recursion() -> None:  #209 (line in Coconut source)
    # (from the package's own test_recursion1)
    event, fire = _event()  #211 (line in Coconut source)
    doubled: Event[int] = apply(laterB(lambda: counter).__fmap__(lambda n: (lambda _: n)), event)  #212 (line in Coconut source)
    seen = _watched(doubled)  #213 (line in Coconut source)
    counter: Behavior[int] = unIO(accumB(0, doubled.__fmap__(lambda _: (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #214 (line in Coconut source)
    consume(map(fire, [(),] * 3))  #215 (line in Coconut source)
    assert seen == [0, 1, 2]  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recursion)  #209 (line in Coconut source)


def test_tidings() -> None:  #219 (line in Coconut source)
    event, fire = _event()  #220 (line in Coconut source)
    other, fire_other = _event()  #221 (line in Coconut source)
    pair = tidings(Behavior.__pure__(1), event).__fmap__(lambda x: (lambda y: (x, y))).__ap__(  #222 (line in Coconut source)
        tidings(Behavior.__pure__("a"), other))  #223 (line in Coconut source)
    seen = _watched(pair.rumors)  #225 (line in Coconut source)
    fire(2)  #226 (line in Coconut source)
    fire_other("b")  #227 (line in Coconut source)
    assert seen == [(2, "a"), (1, "b")]  #228 (line in Coconut source)
    assert unIO(currentValue(pair.facts)) == (1, "a")  #229 (line in Coconut source)


# Pointers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tidings)  #219 (line in Coconut source)


def test_remote_ptrs() -> None:  #235 (line in Coconut source)
    vendor = unIO(newVendor)  #236 (line in Coconut source)
    gone: T.List[str] = []  #237 (line in Coconut source)
    coupon, other = unIO(newCoupon(vendor)), unIO(newCoupon(vendor))  #238 (line in Coconut source)
    assert coupon != other, TYPE_CHECKING or _coconut_assert_msg('coupon != other', 'coupon', coupon, 'other', other)  #239 (line in Coconut source)
    ptrs = [unIO(newRemotePtr(c, c * 2, vendor)) for c in (coupon, other)]  #240 (line in Coconut source)
    unIO(addFinalizer(ptrs[1], IO(lambda: gone.append("other"))))  #241 (line in Coconut source)
    assert unIO(lookup(coupon, vendor)) == Just(ptrs[0])  #242 (line in Coconut source)
    assert unIO(withRemotePtr(ptrs[0], lambda c, x: IO.__pure__((c, x)))) == (  #243 (line in Coconut source)
        coupon,  #244 (line in Coconut source)
        coupon * 2)  #245 (line in Coconut source)
    # It's there for as long as something that it's reachable from is:
    unIO(addReachable(ptrs[0], ptrs.pop()))  #248 (line in Coconut source)
    gc.collect()  #249 (line in Coconut source)
    assert not gone and (isinstance)(unIO(lookup(other, vendor)), Just)  #250 (line in Coconut source)
    unIO(clearReachable(ptrs[0]))  #251 (line in Coconut source)
    gc.collect()  #252 (line in Coconut source)
    assert gone == ["other",] and unIO(lookup(other, vendor)) == nothing  #253 (line in Coconut source)
    unIO(destroy(ptrs[0]))  #254 (line in Coconut source)
    assert unIO(lookup(coupon, vendor)) == nothing  #255 (line in Coconut source)


# Code:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_remote_ptrs)  #235 (line in Coconut source)


def test_ffi() -> None:  #261 (line in Coconut source)
    assert toCode(ffi("$(%1).prop('checked', %2) %% %1", "#a\"</b>", True)) == (  #262 (line in Coconut source)
        "$(\"#a\\\"</b>\").prop('checked', true) % \"#a\\\"</b>\"")  #263 (line in Coconut source)
    assert toCode(ffi("f(%1,%2,%3)", 1.5, [1, "é"], None)) == 'f(1.5,[1,"é"],null)'  #265 (line in Coconut source)
    # What's in an argument isn't replaced:
    assert toCode(ffi("f(%1,%2)", "%2", "x")) == 'f("%2","x")'  #267 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: toCode(ffi("f(%1,%2)", 1))), ValueError)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ffi)  #261 (line in Coconut source)


def test_code_for_types() -> None:  #271 (line in Coconut source)
    assert wrapCode(str, "x") == "(x).toString()"  #272 (line in Coconut source)
    assert wrapCode(UI.JSObject, "x") == "Haskell.getStablePtr(x)"  #273 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[UI.JSObject]  #274 (line in Coconut source)
    assert wrapCode(_coconut.Annotated['_coconut.typing.Sequence[UI.JSObject]', _coconut_type_expr_0], "x") == "Haskell.map(Haskell.getStablePtr, x)"  #274 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #275 (line in Coconut source)
    assert wrapCode(int, "x") == wrapCode(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_1], "x") == "x"  #275 (line in Coconut source)
    assert convertArguments([int, str]) == "[arguments[0],(arguments[1]).toString()]"  #276 (line in Coconut source)
    assert convertArguments([]) == "[]"  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_code_for_types)  #271 (line in Coconut source)


def test_colors() -> None:  #280 (line in Coconut source)
    assert UI.rgbString(UI.RGB(255, 10, 0)) == "#FF0A00"  #281 (line in Coconut source)
    assert UI.rgbString(UI.RGBA(1, 2, 3, 0.5)) == "rgba(1,2,3,0.5)"  #282 (line in Coconut source)


# Windows:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colors)  #280 (line in Coconut source)


@do  #288 (line in Coconut source)
@_coconut_lazy_annotated  #289 (line in Coconut source)
async def _counter(window: Window) -> UI.UI[Unit]:  #289 (line in Coconut source)
    button = await ((set)(UI.id_, "button", (set)(text, "Click me!", UI.button)))  #290 (line in Coconut source)
    count = await accumB(0, UI.click(button).__fmap__(lambda _: (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #291 (line in Coconut source)
    shown = await ((sink)(text, count.__fmap__(str), (set)(UI.id_, "count", UI.span)))  #292 (line in Coconut source)
    await set(title, "Counter", window)  #293 (line in Coconut source)
    return ((_coconut_op_U2b_U3e)(getBody(window), [(_coconut_op_U2b_U3e)((_coconut_op_U7c_U2e)(UI.div, "row big"), [button, shown]),])).__fmap__(  #294 (line in Coconut source)
        const(()))  #295 (line in Coconut source)



def test_counter() -> None:  #299 (line in Coconut source)
    def clicks(page: Page) -> None:  #300 (line in Coconut source)
        page.shows("count", "0")  #301 (line in Coconut source)
        assert page.title == "Counter" and page.reload  #302 (line in Coconut source)
        page.by_id("button").fire("click", [])  #303 (line in Coconut source)
        page.shows("count", "1")  #304 (line in Coconut source)
        page.by_id("button").fire("click", [])  #305 (line in Coconut source)
        page.by_id("button").fire("click", [])  #306 (line in Coconut source)
        page.shows("count", "3")  #307 (line in Coconut source)
        assert page.body.nodes[0].attrs == {"class": "row big"}  #308 (line in Coconut source)
        assert page.body.shown() == "Click me!3"  #309 (line in Coconut source)

    # Each window has its own:
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clicks, None, lambda: {"Page": lambda: Page})  #300 (line in Coconut source)


    with_server(  #312 (line in Coconut source)
        _counter,  #313 (line in Coconut source)
        lambda port: (const(None))((with_client(port, clicks), with_client(port, clicks))))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_counter)  #299 (line in Coconut source)


def test_inputs_that_follow_each_other() -> None:  #318 (line in Coconut source)
    def convert(func: _coconut.typing.Callable[[float], float]) -> _coconut.typing.Callable[[str], str]:  #319 (line in Coconut source)
        return lambda s: f"{func(float(s)):.2f}" if s.replace(".", "", 1).isdigit() else "-"  #320 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "str": lambda: str})  #319 (line in Coconut source)


    @do  #322 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #323 (line in Coconut source)
    async def converter(window: Window) -> UI.UI[Unit]:  #323 (line in Coconut source)
        dollar = await ((set)(UI.id_, "dollar", UI.input))  #324 (line in Coconut source)
        euro = await ((set)(UI.id_, "euro", UI.input))  #325 (line in Coconut source)
        euros = await stepper("0", UI.valueChange(euro))  #326 (line in Coconut source)
        dollars = await stepper("0", UI.valueChange(dollar))  #327 (line in Coconut source)
        await sink(value, dollars.__fmap__(convert((_coconut_complex_partial(_coconut.operator.mul, {1: 0.7}, 2, ())))), euro)  #328 (line in Coconut source)
        await sink(value, euros.__fmap__(convert((_coconut_complex_partial(_coconut.operator.truediv, {1: 0.7}, 2, ())))), dollar)  #329 (line in Coconut source)
        return ((_coconut_op_U2b_U3e)(getBody(window), [grid([[string("$"), dollar], [string("€"), euro]]),])).__fmap__(  #330 (line in Coconut source)
            const(()))  #331 (line in Coconut source)


    def types(page: Page) -> None:  #334 (line in Coconut source)
        @_coconut_tco  #335 (line in Coconut source)
        def value_of(name: str) -> str:  #335 (line in Coconut source)
            return _coconut_tail_call_of(page.by_id(name).val)()  #335 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(value_of, None, lambda: {"str": lambda: str})  #335 (line in Coconut source)


        page.until(  #336 (line in Coconut source)
            lambda: page.getElementById("euro") is not None and value_of(  #337 (line in Coconut source)
                "dollar"  #338 (line in Coconut source)
            ) == "0.00")  #339 (line in Coconut source)
        page.by_id("dollar").type_in("10")  #341 (line in Coconut source)
        page.until(lambda: value_of("euro") == "7.00")  #342 (line in Coconut source)
        page.by_id("euro").type_in("x")  #343 (line in Coconut source)
        page.until(lambda: value_of("dollar") == "-")  #344 (line in Coconut source)
        assert page.body.shown() == "$€"  #345 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(types, None, lambda: {"Page": lambda: Page})  #334 (line in Coconut source)


    with_page(converter, types)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inputs_that_follow_each_other)  #318 (line in Coconut source)


def test_people() -> None:  #350 (line in Coconut source)
    def uses(page: Page) -> None:  #351 (line in Coconut source)
        def names() -> T.List[str]:  #352 (line in Coconut source)
            return [x.shown() for x in page.body.find("option")]  #352 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(names, None, lambda: {"T": lambda: T, "str": lambda: str})  #352 (line in Coconut source)


        def button(name: str) -> Fake:  #354 (line in Coconut source)
            return [x for x in page.body.find("button") if x.shown() == name  #355 (line in Coconut source)
                ][0]  #356 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(button, None, lambda: {"str": lambda: str, "Fake": lambda: Fake})  #354 (line in Coconut source)


        page.until(lambda: page.body.nodes and page.body.find("select"))  #358 (line in Coconut source)
        search, first, last = page.body.find("input")  #359 (line in Coconut source)
        box, = page.body.find("select")  #360 (line in Coconut source)
        page.until(lambda: first.prop("disabled") and box.prop("selectedIndex") == -1)  #361 (line in Coconut source)
        button("Create").fire("click", [])  #362 (line in Coconut source)
        page.until(lambda: names() == ["Example, Emil",] and first.val() == "Emil")  #363 (line in Coconut source)
        page.until(  #364 (line in Coconut source)
            lambda: box.prop("selectedIndex") == 0 and first.prop("disabled") is False)  #365 (line in Coconut source)
        last.type_in("Noether")  #367 (line in Coconut source)
        page.until(lambda: names() == ["Noether, Emil",])  #368 (line in Coconut source)
        first.type_in("Emmy")  #369 (line in Coconut source)
        page.until(lambda: names() == ["Noether, Emmy",])  #370 (line in Coconut source)
        button("Create").fire("click", [])  #371 (line in Coconut source)
        page.until(  #372 (line in Coconut source)
            lambda: names() == ["Example, Emil", "Noether, Emmy"] and first.val() == "Emil")  #373 (line in Coconut source)
        search.type_in("no")  #375 (line in Coconut source)
        page.until(lambda: names() == ["Noether, Emmy",] and first.prop("disabled"))  #376 (line in Coconut source)
        search.type_in("")  #377 (line in Coconut source)
        page.until(lambda: names() == ["Example, Emil", "Noether, Emmy"])  #378 (line in Coconut source)
        box.prop("selectedIndex", 1)  #379 (line in Coconut source)
        box.fire("change", [])  #380 (line in Coconut source)
        page.until(lambda: first.val() == "Emmy" and last.val() == "Noether")  #381 (line in Coconut source)
        button("Delete").fire("click", [])  #382 (line in Coconut source)
        page.until(lambda: names() == ["Example, Emil",] and first.prop("disabled"))  #383 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(uses, None, lambda: {"Page": lambda: Page})  #351 (line in Coconut source)


    with_page(people.setup, uses)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_people)  #350 (line in Coconut source)


def test_finding_and_changing_elements() -> None:  #388 (line in Coconut source)
    @do  #389 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #390 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #390 (line in Coconut source)
        items = [await ((_coconut_op_U2b_U3e)((_coconut_op_U7c_U2e)(UI.li, "item"), [string(s),])) for s in "abc"]  #391 (line in Coconut source)
        many = await ((set)(style, [("color", "red"),], (set)(UI.id_, "list", UI.ul)))  #392 (line in Coconut source)
        await ((_coconut_op_U2b_U3e)(getBody(window), [(_coconut_op_U2b_U3e)(many, items),]))  #393 (line in Coconut source)
        found = await getElementsByClassName(window, "item")  #394 (line in Coconut source)
        same = await getElementById(window, "list")  #395 (line in Coconut source)
        missing = await getElementById(window, "nope")  #396 (line in Coconut source)
        await UI.delete(found[1])  #397 (line in Coconut source)
        tags = await getElementsByTagName(window, "li")  #398 (line in Coconut source)
        await ((set)(UI.children, [tags[1], tags[0]], many))  #399 (line in Coconut source)
        facts = [  #400 (line in Coconut source)
            found == items,  #401 (line in Coconut source)
            same.__fmap__((_coconut_complex_partial(_coconut.operator.eq, {1: many}, 2, ()))) == Just(True),  #402 (line in Coconut source)
            missing == nothing,  #403 (line in Coconut source)
            len(tags)]  #404 (line in Coconut source)
        await ((_coconut_op_U2b_U3e)(  #406 (line in Coconut source)
            getBody(window),  #407 (line in Coconut source)
            [(set)(text, json.dumps(facts), (set)(UI.id_, "facts", UI.p)),]))  #408 (line in Coconut source)
        return liftIOLater(UI.runUI(window, set(title, "done", window)))  #410 (line in Coconut source)


    def looks(page: Page) -> None:  #412 (line in Coconut source)
        page.shows("facts", "[true, true, true, 2]")  #413 (line in Coconut source)
        page.until(lambda: page.title == "done")  #414 (line in Coconut source)
        assert page.by_id("list").shown() == "ca" and page.by_id("list").style == {  #415 (line in Coconut source)
            "color": "red"}  #416 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks, None, lambda: {"Page": lambda: Page})  #412 (line in Coconut source)


    with_page(setup, looks)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_finding_and_changing_elements)  #388 (line in Coconut source)


def test_javascript_errors() -> None:  #422 (line in Coconut source)
    @do  #423 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #424 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #424 (line in Coconut source)
        @_coconut_tco  #425 (line in Coconut source)
        def told(exc: JavaScriptException) -> UI.UI[str]:  #425 (line in Coconut source)
            return _coconut_tail_call_of(UI.UI.__pure__)(str(exc))  #425 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(told, None, lambda: {"JavaScriptException": lambda: JavaScriptException, "UI": lambda: UI, "str": lambda: str})  #425 (line in Coconut source)


        message = await catch(callFunction(int, ffi("missing(%1)", 1)), told)  #426 (line in Coconut source)
        two = await callFunction(int, ffi("%1 + 1", 1))  #427 (line in Coconut source)
        await callFunction(Unit, ffi("1"))  #428 (line in Coconut source)
        _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #429 (line in Coconut source)
        listed = await callFunction(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_2], ffi("[1, 2]"))  #429 (line in Coconut source)
        return set(title, f"{message} {two} {listed}", window).__fmap__(const(()))  #430 (line in Coconut source)


    @_coconut_tco  #432 (line in Coconut source)
    def looks(page: Page) -> None:  #432 (line in Coconut source)
        return _coconut_tail_call_of(page.until)(lambda: page.title == (  #432 (line in Coconut source)
            "JavaScript error: NameError: name 'missing' is not defined 2 [1, 2]"))  #433 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks, None, lambda: {"Page": lambda: Page})  #432 (line in Coconut source)


    with_page(setup, looks)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_javascript_errors)  #422 (line in Coconut source)


def test_exported_functions() -> None:  #439 (line in Coconut source)
    @do  #440 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #441 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #441 (line in Coconut source)
        func = await ffiExport(  #442 (line in Coconut source)
            lambda x, y: UI.runUI(window, set(title, f"{x!r} {y!r}", window)), int, str)  #443 (line in Coconut source)
        action = await ffiExport(UI.runUI(window, set(title, "nothing", window)))  #445 (line in Coconut source)
        return runFunction(  #446 (line in Coconut source)
            ffi("connection.names.update({'f': %1, 'g': %2})", func, action))  #447 (line in Coconut source)


    def calls(page: Page) -> None:  #450 (line in Coconut source)
        page.until(lambda: "f" in page.names)  #451 (line in Coconut source)
        page.names["f"](3, "x")  #452 (line in Coconut source)
        page.until(lambda: page.title == "3 'x'")  #453 (line in Coconut source)
        page.names["g"]()  #454 (line in Coconut source)
        page.until(lambda: page.title == "nothing")  #455 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(calls, None, lambda: {"Page": lambda: Page})  #450 (line in Coconut source)


    with_page(setup, calls)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exported_functions)  #439 (line in Coconut source)


def test_what_is_not_used_is_let_go_of() -> None:  #460 (line in Coconut source)
    @do  #461 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #462 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #462 (line in Coconut source)
        button = await ((set)(UI.id_, "more", UI.button))  #463 (line in Coconut source)
        many = await ((set)(UI.id_, "many", UI.div))  #464 (line in Coconut source)
        await on(UI.click, button, lambda _: ((_coconut_op_U2b_U3e)(  #465 (line in Coconut source)
            set(UI.children, [], many), [(_coconut_op_U2b_U3e)(UI.p, [string("one"),]), string("two")])))  #466 (line in Coconut source)
        return ((_coconut_op_U2b_U3e)(getBody(window), [button, many])).__fmap__(const(()))  #468 (line in Coconut source)


    def clicks(page: Page) -> None:  #470 (line in Coconut source)
        def freed() -> int:  #471 (line in Coconut source)
            gc.collect()  #472 (line in Coconut source)
            return sum(("freeStablePtr" in code for code in page.sent))  #473 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(freed, None, lambda: {"int": lambda: int})  #471 (line in Coconut source)


        page.until(lambda: page.getElementById("many") is not None)  #475 (line in Coconut source)
        page.by_id("more").fire("click", [])  #476 (line in Coconut source)
        page.shows("many", "onetwo")  #477 (line in Coconut source)
        known = len(page.pointers)  #478 (line in Coconut source)
        page.by_id("more").fire("click", [])  #479 (line in Coconut source)
        page.until(lambda: freed() > 0)  #480 (line in Coconut source)
        page.until(lambda: (gc.collect(), len(page.pointers) == known)[1])  #481 (line in Coconut source)
        assert page.by_id("many").shown() == "onetwo"  #482 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clicks, None, lambda: {"Page": lambda: Page})  #470 (line in Coconut source)


    with_page(setup, clicks)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_not_used_is_let_go_of)  #460 (line in Coconut source)


def test_disconnecting() -> None:  #487 (line in Coconut source)
    gone = unIO(newEmptyMVar)  #488 (line in Coconut source)

    @do  #490 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #491 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #491 (line in Coconut source)
        timer = await ((set)(UI.interval, 1, UI.timer))  #492 (line in Coconut source)
        count = await accumB(0, UI.tick(timer).__fmap__(lambda _: (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #493 (line in Coconut source)
        await ((_coconut_op_U2b_U3e)(  #494 (line in Coconut source)
            getBody(window),  #495 (line in Coconut source)
            [(sink)(text, count.__fmap__(str), (set)(UI.id_, "ticks", UI.p)),]))  #496 (line in Coconut source)
        # (that there's something to send still doesn't keep the second from being done)
        await on(disconnect, window, lambda _: set(title, "bye", window))  #499 (line in Coconut source)
        await on(disconnect, window, lambda _: liftIO(putMVar(gone, "bye")))  #500 (line in Coconut source)
        return UI.start(timer)  #501 (line in Coconut source)


    with_page(setup, lambda page: page.until(  #503 (line in Coconut source)
        lambda: page.getElementById("ticks") is not None and int(  #504 (line in Coconut source)
            page.by_id("ticks").shown()  #505 (line in Coconut source)
        ) > 3))  #506 (line in Coconut source)
    assert unIO(takeMVar(gone)) == "bye"  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_disconnecting)  #487 (line in Coconut source)


def test_stopping_handlers() -> None:  #511 (line in Coconut source)
    @do  #512 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #513 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #513 (line in Coconut source)
        button = await ((set)(UI.id_, "b", UI.button))  #514 (line in Coconut source)
        seen: IORef[int] = await liftIO(newIORef(0))  #515 (line in Coconut source)
        stop = await onEvent(UI.click(button), lambda _: liftIO(modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #516 (line in Coconut source)
        await on(UI.keydown, button, lambda _: stop)  #517 (line in Coconut source)
        await on(UI.mousemove, button, lambda at: liftIO(readIORef(seen)).__bind__(  #518 (line in Coconut source)
            lambda n: set(title, f"{n} {UI.roundCoordinates(at)}", window)))  #519 (line in Coconut source)
        return ((_coconut_op_U2b_U3e)(getBody(window), [button,])).__fmap__(const(()))  #521 (line in Coconut source)


    def clicks(page: Page) -> None:  #523 (line in Coconut source)
        page.until(lambda: page.getElementById("b") is not None)  #524 (line in Coconut source)
        button = page.by_id("b")  #525 (line in Coconut source)
        page.until(lambda: len(button.handlers) == 3)  #526 (line in Coconut source)
        button.fire("click", [])  #527 (line in Coconut source)
        button.fire("keydown", 65)  #528 (line in Coconut source)
        button.fire("click", [])  #529 (line in Coconut source)
        button.fire("mousemove", [1.2, 3])  #530 (line in Coconut source)
        page.until(lambda: page.title == "1 (1, 3)")  #531 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clicks, None, lambda: {"Page": lambda: Page})  #523 (line in Coconut source)


    with_page(setup, clicks)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stopping_handlers)  #511 (line in Coconut source)


def test_dragging_and_values() -> None:  #536 (line in Coconut source)
    @do  #537 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #538 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #538 (line in Coconut source)
        card = await ((set)(UI.dragData, "it's", (set)(UI.draggable, True, UI.div)))  #539 (line in Coconut source)
        pile = await ((set)(UI.droppable, True, (set)(UI.id_, "pile", UI.div)))  #540 (line in Coconut source)
        box = await ((set)(UI.checked, True, (set)(UI.type_, "checkbox", UI.input)))  #541 (line in Coconut source)
        checked = await UI.get(UI.checked, box)  #542 (line in Coconut source)
        chosen = await UI.get(UI.selection, box)  #543 (line in Coconut source)
        await on(UI.drop, pile, lambda data: set(title, f"{data} {checked} {chosen}", window))  #544 (line in Coconut source)
        await on(UI.checkedChange, box, lambda b: set(title, str(b), window))  #545 (line in Coconut source)
        return ((_coconut_op_U2b_U3e)(getBody(window), [card, pile, box])).__fmap__(const(()))  #546 (line in Coconut source)


    def drags(page: Page) -> None:  #548 (line in Coconut source)
        page.until(lambda: len(page.body.nodes) == 3 and page.body.nodes[2].handlers)  #549 (line in Coconut source)
        card, pile, box = page.body.nodes  #550 (line in Coconut source)
        assert card.attrs == {  #551 (line in Coconut source)
            "draggable": "true",  #552 (line in Coconut source)
            "ondragstart": "event.dataTransfer.setData('dragData', \"it's\")"}  #553 (line in Coconut source)
        assert pile.attrs["ondrop"] == "event.preventDefault()", TYPE_CHECKING or _coconut_assert_msg('pile.attrs["ondrop"] == "event.preventDefault()"', 'pile.attrs["ondrop"]', pile.attrs["ondrop"])  #555 (line in Coconut source)
        pile.fire("drop", ["it's",])  #556 (line in Coconut source)
        page.until(lambda: page.title == "it's True Nothing()")  #557 (line in Coconut source)
        box.prop("checked", False)  #558 (line in Coconut source)
        box.fire("change", [])  #559 (line in Coconut source)
        page.until(lambda: page.title == "False")  #560 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drags, None, lambda: {"Page": lambda: Page})  #548 (line in Coconut source)


    with_page(setup, drags)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dragging_and_values)  #536 (line in Coconut source)


def test_svg() -> None:  #565 (line in Coconut source)
    @do  #566 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #567 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #567 (line in Coconut source)
        circle = (  #568 (line in Coconut source)
            (set)(A.pathLength, 2.5,  #571 (line in Coconut source)
            (set)(A.cx, "100",  #570 (line in Coconut source)
            SVG.circle)))  #569 (line in Coconut source)
        svg = (  #573 (line in Coconut source)
            (set)(A.stroke_width, "4",  #576 (line in Coconut source)
            (set)(A.width, "150",  #575 (line in Coconut source)
            SVG.svg)))  #574 (line in Coconut source)
        return ((_coconut_op_U2b_U3e)(getBody(window), [(_coconut_op_U2b_U3e)(svg, [circle,]),])).__fmap__(const(()))  #578 (line in Coconut source)


    def looks(page: Page) -> None:  #580 (line in Coconut source)
        page.until(lambda: page.body.find("circle"))  #581 (line in Coconut source)
        svg, = page.body.nodes  #582 (line in Coconut source)
        assert (svg.tag, svg.attrs) == ("svg", {"width": "150", "stroke-width": "4"})  #583 (line in Coconut source)
        assert svg.nodes[0].attrs == {"cx": "100", "pathLength": "2.5"}  #584 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks, None, lambda: {"Page": lambda: Page})  #580 (line in Coconut source)


    with_page(setup, looks)  #586 (line in Coconut source)


# The server:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_svg)  #565 (line in Coconut source)


def _get(url: str) -> (_coconut.typing.Tuple[str, str]):  #592 (line in Coconut source)
    with urllib.request.urlopen(url, timeout=20) as answer:  #593 (line in Coconut source)
        return answer.headers["Content-Type"], answer.read().decode("utf-8")  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #592 (line in Coconut source)


def _status(url: str) -> int:  #597 (line in Coconut source)
    try:  #598 (line in Coconut source)
        with urllib.request.urlopen(url, timeout=20) as answer:  #599 (line in Coconut source)
            return answer.status  #600 (line in Coconut source)
    except urllib.error.HTTPError as exc:  #601 (line in Coconut source)
        exc.close()  #602 (line in Coconut source)
        return exc.code  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_status)  #597 (line in Coconut source)


def test_files(tmp_path) -> None:  #606 (line in Coconut source)
    (tmp_path / "static").mkdir()  #607 (line in Coconut source)
    (tmp_path / "static" / "own.html").write_text("<p>My own page", encoding="utf-8")  #608 (line in Coconut source)
    (tmp_path / "a b.txt").write_text("hé", encoding="utf-8")  #609 (line in Coconut source)

    @do  #611 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #612 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #612 (line in Coconut source)
        file = await loadFile("text/plain; charset=utf-8", str(tmp_path / "a b.txt"))  #613 (line in Coconut source)
        folder = await loadDirectory(str(tmp_path / "static"))  #614 (line in Coconut source)
        return set(title, f"{file} {folder}", window).__fmap__(const(()))  #615 (line in Coconut source)


    def looks(port: int) -> None:  #617 (line in Coconut source)
        base = f"http://127.0.0.1:{port}"  #618 (line in Coconut source)

        def finds(page: Page) -> None:  #620 (line in Coconut source)
            page.until(lambda: page.title)  #621 (line in Coconut source)
            file, folder = page.title.split(" ")  #622 (line in Coconut source)
            assert _get(base + file) == ("text/plain; charset=utf-8", "hé")  #623 (line in Coconut source)
            assert _get(f"{base}{folder}/own.html")[1] == "<p>My own page"  #624 (line in Coconut source)
            assert _status(f"{base}{folder}/../a%20b.txt") in (403, 404)  #625 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(finds, None, lambda: {"Page": lambda: Page})  #620 (line in Coconut source)


        with_client(port, finds)  #627 (line in Coconut source)
        assert _get(base)[1] == "<p>My own page"  #628 (line in Coconut source)
        assert _get(base + "/static/own.html")[1] == "<p>My own page"  #629 (line in Coconut source)
        assert _get(base + "/haskell.js") == (  #630 (line in Coconut source)
            "application/javascript; charset=utf-8", jsDriverCode)  #631 (line in Coconut source)
        assert _status(base + "/nope") == _status(base + "/file/nope") == 404  #633 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks, None, lambda: {"int": lambda: int})  #617 (line in Coconut source)


    with_server(setup, looks, quiet._replace(  #635 (line in Coconut source)
        jsStatic=Just(str(tmp_path / "static")), jsCustomHTML=Just("own.html")))  #636 (line in Coconut source)
    with_server(setup, lambda port: _check_default_page(port))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #606 (line in Coconut source)


def _check_default_page(port: int) -> None:  #641 (line in Coconut source)
    kind, page = _get(f"http://127.0.0.1:{port}/")  #642 (line in Coconut source)
    assert kind == "text/html; charset=utf-8" and "Haskell.initFFI()" in page  #643 (line in Coconut source)
    assert _status(f"http://127.0.0.1:{port}/static/own.html") == 404  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_default_page)  #641 (line in Coconut source)


def test_other_websites_are_refused() -> None:  #647 (line in Coconut source)
    @do  #648 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Window": lambda: not TYPE_CHECKING and Window, "UI": lambda: not TYPE_CHECKING and UI, "Unit": lambda: not TYPE_CHECKING and Unit})  #649 (line in Coconut source)
    async def setup(window: Window) -> UI.UI[Unit]:  #649 (line in Coconut source)
        return set(title, str(window.jsWindow.getCookies), window).__fmap__(const(()))  #650 (line in Coconut source)


    @_coconut_tco  #652 (line in Coconut source)
    def titled(page: Page) -> None:  #652 (line in Coconut source)
        return _coconut_tail_call_of(page.until)(  #652 (line in Coconut source)
            lambda: page.title == "[(b'a', b'1'), (b'b', b'2')]")  #653 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(titled, None, lambda: {"Page": lambda: Page})  #652 (line in Coconut source)


    def connects(port: int) -> None:  #656 (line in Coconut source)
        cookies = (mk(b"Cookie"), b"a=1; b=2")  #657 (line in Coconut source)
        with_client(  #658 (line in Coconut source)
            port, titled, [cookies, (mk(b"Origin"), f"http://127.0.0.1:{port}".encode())])  #659 (line in Coconut source)
        assert (isinstance)(raised(  #661 (line in Coconut source)
            lambda: with_client(port, titled, [(mk(b"Origin"), b"http://example.com"),])),  #662 (line in Coconut source)
            HandshakeException)  #663 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects, None, lambda: {"int": lambda: int})  #656 (line in Coconut source)


    with_server(setup, connects)  #665 (line in Coconut source)
    with_server(setup, lambda port: with_client(  #666 (line in Coconut source)
        port,  #667 (line in Coconut source)
        titled,  #668 (line in Coconut source)
        [(mk(b"Origin"), b"http://example.com"), (mk(b"Cookie"), b"a=1; b=2")]),  #669 (line in Coconut source)
        quiet._replace(jsCheckOrigin=False))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_websites_are_refused)  #647 (line in Coconut source)


def test_messages_that_make_no_sense() -> None:  #673 (line in Coconut source)
    logged = unIO(newEmptyMVar)  #674 (line in Coconut source)

    def talks(page: Page) -> None:  #676 (line in Coconut source)
        page.shows("count", "0")  #677 (line in Coconut source)
        consume(  #678 (line in Coconut source)
            map(  #679 (line in Coconut source)
                page.send, [  #680 (line in Coconut source)
                    {"tag": "Nonsense"},  #682 (line in Coconut source)
                    3,  #683 (line in Coconut source)
                    {"tag": "Event", "name": "99", "arguments": []}]))  #684 (line in Coconut source)
        page.by_id("button").fire("click", [])  #688 (line in Coconut source)
        page.shows("count", "1")  #689 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talks, None, lambda: {"Page": lambda: Page})  #676 (line in Coconut source)


    with_page(_counter, talks, quiet._replace(jsLog=lambda msg: (  #691 (line in Coconut source)
        isEmptyMVar(logged).__bind__(  #692 (line in Coconut source)
            lambda first: putMVar(logged, msg) if first else IO.__pure__(())))))  #693 (line in Coconut source)
    assert "Error parsing client message {'tag': 'Nonsense'}" in unIO(takeMVar(logged))  #696 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages_that_make_no_sense)  #673 (line in Coconut source)
