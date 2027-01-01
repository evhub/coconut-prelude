#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x51159299

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/threepenny_helpers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A page for the tests of Graphics.UI.Threepenny, without a browser: the code that
a server sends for one is also Python, except for a few names, which makes it
easy to run (and to see what a user interface does with it).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import json as _json  #7 (line in Coconut source)
import re as _re  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Config  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import guiApplication  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import UI  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Window  #13 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication  #14 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #15 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #15 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #15 (line in Coconut source)
from prelude.Network.WebSockets import runClientWith  #15 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #15 (line in Coconut source)
from prelude.System.Timeout import timeout  #18 (line in Coconut source)


class Text(str):  #21 (line in Coconut source)
    def toString(self) -> Text:  #22 (line in Coconut source)
        return self  #22 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #22 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #22 (line in Coconut source)

class Fake():  #25 (line in Coconut source)
    """An element, or a list of them, as far as it's needed."""  #26 (line in Coconut source)

    def __init__(self, page: T.Any, tag: str) -> None:  #28 (line in Coconut source)
        self.page, self.tag = page, tag  # NOQA (a mutable element)  #29 (line in Coconut source)
        self.nodes: T.List[Fake] = []  # NOQA  #30 (line in Coconut source)
        self.parent: _coconut.typing.Optional[Fake] = None  # NOQA  #31 (line in Coconut source)
        self.attrs: T.Dict[str, str] = {}  # NOQA  #32 (line in Coconut source)
        self.props: T.Dict[str, T.Any] = {}  # NOQA  #33 (line in Coconut source)
        self.style: T.Dict[str, str] = {}  # NOQA  #34 (line in Coconut source)
        self.handlers: T.Dict[str, T.Any] = {}  # NOQA  #35 (line in Coconut source)
        self.own_text = ""  # NOQA  #36 (line in Coconut source)


    def text(self, s: str) -> None:  #38 (line in Coconut source)
        self.contents().detach()  #39 (line in Coconut source)
        self.own_text = s  # NOQA (a mutable element)  #40 (line in Coconut source)


    def html(self, s: str) -> None:  #42 (line in Coconut source)
        self.text(s)  #43 (line in Coconut source)


    def attr(self, name: str, x: str) -> None:  #45 (line in Coconut source)
        self.attrs[name] = x  # NOQA (a mutable element)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def prop(self, name: str, *x: T.Any) -> T.Any:  #48 (line in Coconut source)
        if x:  #49 (line in Coconut source)
            self.props[name] = x[0]  # NOQA (a mutable element)  #50 (line in Coconut source)
        return _coconut_tail_call_of(self.props.get)(name)  #51 (line in Coconut source)


    def val(self, *x: str) -> Text:  #53 (line in Coconut source)
        if x:  #54 (line in Coconut source)
            self.props["value"] = x[0]  # NOQA (a mutable element)  #55 (line in Coconut source)
        return Text(self.props.get("value", ""))  #56 (line in Coconut source)


    def append(self, child: Fake) -> None:  #58 (line in Coconut source)
        child.detach()  #59 (line in Coconut source)
        child.parent = self  # NOQA (a mutable element)  #60 (line in Coconut source)
        self.nodes.append(child)  # NOQA (what the test records)  #61 (line in Coconut source)


    def detach(self) -> None:  #63 (line in Coconut source)
        if self.parent is not None:  #64 (line in Coconut source)
            self.parent.nodes[:] = [x for x in self.parent.nodes if x is not self]  # NOQA  #65 (line in Coconut source)
            self.parent = None  # NOQA (a mutable element)  #66 (line in Coconut source)


    def contents(self) -> T.Any:  #68 (line in Coconut source)
        return _Several(list(self.nodes))  #68 (line in Coconut source)


    def all(self) -> T.List[Fake]:  #70 (line in Coconut source)
        return [self,] + [y for x in self.nodes for y in x.all()]  #70 (line in Coconut source)


    def shown(self) -> str:  #72 (line in Coconut source)
        return self.own_text + "".join(map(((lambda _coconut_obj: _coconut_obj.shown()) if TYPE_CHECKING else _coconut.operator.methodcaller("shown")), self.nodes))  #72 (line in Coconut source)


    def find(self, tag: str) -> T.List[Fake]:  #74 (line in Coconut source)
        return [x for x in self.all() if x.tag == tag]  #74 (line in Coconut source)


    def fire(self, event: str, *args: T.Any) -> None:  #76 (line in Coconut source)
        """What a browser does when something happens to an element."""  #77 (line in Coconut source)
        self.handlers[event](*args)  #78 (line in Coconut source)


    def type_in(self, s: str) -> None:  #80 (line in Coconut source)
        self.val(s)  #81 (line in Coconut source)
        # (entry doesn't listen to all of these, and neither do others)
        listened_to = [  #83 (line in Coconut source)
            name for name in ("focus", "input", "blur") if name in self.handlers]  #84 (line in Coconut source)
        consume(map((lambda name: self.fire(name, [])), listened_to))  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #86 (line in Coconut source)

class _Several():  #89 (line in Coconut source)
    def __init__(self, items: T.List[Fake]) -> None:  #90 (line in Coconut source)
        self.items = items  # NOQA (initialization)  #91 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def detach(self) -> None:  #93 (line in Coconut source)
        return _coconut_tail_call_of((const(None)))(consume(map(((lambda _coconut_obj: _coconut_obj.detach()) if TYPE_CHECKING else _coconut.operator.methodcaller("detach")), self.items)))  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

class Page():  #97 (line in Coconut source)
    """
    A page that's connected to a server: until(cond) does what that says until
    cond is true, and sent is all of the code that it had to run.
    """  #101 (line in Coconut source)

    def __init__(self, connection: Connection) -> None:  #103 (line in Coconut source)
        self.connection = connection  # NOQA (a mutable page)  #104 (line in Coconut source)
        self.pointers: T.Dict[str, T.Any] = {}  # NOQA  #105 (line in Coconut source)
        self.made = 0  # NOQA  #106 (line in Coconut source)
        self.sent: T.List[str] = []  # NOQA  #107 (line in Coconut source)
        self.head, self.body = Fake(self, "head"), Fake(self, "body")  # NOQA  #108 (line in Coconut source)
        self.title = ""  # NOQA  #109 (line in Coconut source)
        self.reload: _coconut.typing.Optional[bool] = None  # NOQA  #110 (line in Coconut source)
        self.names = {"S": ident, "document": self, "connection": self, "Haskell": self, "true": True, "false": False, "null": None}  # NOQA  #111 (line in Coconut source)

    # What the code uses:


    def createElement(self, tag: str) -> Fake:  #123 (line in Coconut source)
        return Fake(self, tag)  #123 (line in Coconut source)


    def createElementNS(self, _: str, tag: str) -> Fake:  #125 (line in Coconut source)
        return Fake(self, tag)  #125 (line in Coconut source)


    def getElementById(self, name: str) -> _coconut.typing.Optional[Fake]:  #127 (line in Coconut source)
        return ([x for x in self.body.all() if x.attrs.get("id") == name] + [None,]  #128 (line in Coconut source)
            )[0]  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def getElementsByTagName(self, tag: str) -> T.List[Fake]:  #131 (line in Coconut source)
        return _coconut_tail_call_of(self.body.find)(tag)  #131 (line in Coconut source)


    def getElementsByClassName(self, name: str) -> T.List[Fake]:  #133 (line in Coconut source)
        return [x for x in self.body.all() if name in x.attrs.get("class", "").split()]  #134 (line in Coconut source)


    def setReloadOnDisconnect(self, x: bool) -> None:  #136 (line in Coconut source)
        self.reload = x  # NOQA (a mutable page)  #137 (line in Coconut source)


    def imposeStablePtr(self, x: T.Any, ptr: str) -> None:  #139 (line in Coconut source)
        self.pointers[ptr] = x  # NOQA (a mutable page)  #140 (line in Coconut source)


    def getStablePtr(self, x: T.Any) -> str:  #142 (line in Coconut source)
        if x is None:  #143 (line in Coconut source)
            raise TypeError("null has no properties")  #144 (line in Coconut source)
        known = [ptr for ptr, y in self.pointers.items() if y is x]  #145 (line in Coconut source)
        if known:  #146 (line in Coconut source)
            return known[0]  #147 (line in Coconut source)
        self.made += 1  # NOQA (a mutable page)  #148 (line in Coconut source)
        self.imposeStablePtr(x, f"js-{self.made}")  #149 (line in Coconut source)
        return f"js-{self.made}"  #150 (line in Coconut source)


    def deRefStablePtr(self, ptr: str) -> T.Any:  #152 (line in Coconut source)
        return self.pointers[ptr]  #152 (line in Coconut source)


    def freeStablePtr(self, ptr: str) -> None:  #154 (line in Coconut source)
        self.pointers.pop(ptr, None)  # NOQA (what the test records)  #155 (line in Coconut source)


    def map(self, func: T.Any, xs: T.Any) -> T.List[T.Any]:  #157 (line in Coconut source)
        return [func(x) for x in xs]  #157 (line in Coconut source)


    def on(self, el: Fake, name: str, func: T.Any) -> None:  #159 (line in Coconut source)
        el.handlers[name] = func  # NOQA (a mutable element)  #160 (line in Coconut source)


    def newEvent(self, name: str, _: str) -> T.Any:  #162 (line in Coconut source)
        return lambda *args: self.send({"tag": "Event", "name": name, "arguments": list(args)})  #163 (line in Coconut source)

    # Talking to the server:


    def send(self, msg: T.Any) -> None:  #167 (line in Coconut source)
        unIO(sendTextData(self.connection, _json.dumps(msg)))  #168 (line in Coconut source)


    def step(self) -> None:  #170 (line in Coconut source)
        msg = _json.loads(unIO(receiveData(str, self.connection)))  #171 (line in Coconut source)
        code = _re.sub(r";+", ";", str(msg.get("contents")).replace("$(", "S("))  #172 (line in Coconut source)
        self.sent.append(code)  # NOQA (what the test records)  #173 (line in Coconut source)
        if msg["tag"] == "RunEval":  #174 (line in Coconut source)
            exec(code.strip(";"), self.names)  #175 (line in Coconut source)
        elif msg["tag"] == "CallEval":  #176 (line in Coconut source)
            self.send(self.answer(code))  #177 (line in Coconut source)


    def answer(self, code: str) -> T.Any:  #179 (line in Coconut source)
        try:  #180 (line in Coconut source)
            return {"tag": "Result", "contents": eval(code, self.names)}  #181 (line in Coconut source)
        except Exception as exc:  #182 (line in Coconut source)
            return {"tag": "Exception", "contents": f"{type(exc).__name__}: {exc}"}  #183 (line in Coconut source)


    def until(self, cond: _coconut.typing.Callable[[], T.Any]) -> None:  #185 (line in Coconut source)
        waited = unIO(timeout(20000000, IO(lambda: self._until(cond))))  #186 (line in Coconut source)
        assert (isinstance)(waited, Just), f"waited for too long: {self.body.shown()!r}"  #187 (line in Coconut source)


    def _until(self, cond: _coconut.typing.Callable[[], T.Any]) -> None:  #189 (line in Coconut source)
        while not cond():  #190 (line in Coconut source)
            self.step()  #191 (line in Coconut source)


    def by_id(self, name: str) -> Fake:  #193 (line in Coconut source)
        found = self.getElementById(name)  #194 (line in Coconut source)
        assert found is not None, TYPE_CHECKING or _coconut_assert_msg('found is not None', 'found', found)  #195 (line in Coconut source)
        return found  #196 (line in Coconut source)


    @_coconut_tco  #198 (line in Coconut source)
    def shows(self, name: str, text: str) -> None:  #198 (line in Coconut source)
        return _coconut_tail_call_of(self.until)(  #198 (line in Coconut source)
            lambda: [x.shown() for x in self.body.all() if x.attrs.get("id") == name] == [text,])  #199 (line in Coconut source)


    # (pytest shows what's printed if a test fails)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #198 (line in Coconut source)

quiet = Config(jsLog=lambda msg: IO(lambda: print(msg)))  #204 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def with_page(  #207 (line in Coconut source)
    setup: _coconut.typing.Callable[[Window], UI[T.Any]],  #208 (line in Coconut source)
    test: _coconut.typing.Callable[[Page], None],  #209 (line in Coconut source)
    config: Config=quiet) -> None:  #210 (line in Coconut source)
    return _coconut_tail_call_of(with_server)(setup, lambda port: with_client(port, test), config)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_page)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def with_server(  #214 (line in Coconut source)
    setup: _coconut.typing.Callable[[Window], UI[T.Any]],  #215 (line in Coconut source)
    test: _coconut.typing.Callable[[int], None],  #216 (line in Coconut source)
    config: Config=quiet) -> None:  #217 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #219 (line in Coconut source)
        testWithApplication(guiApplication(config, setup), lambda port: IO(lambda: test(port))))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_server)  #214 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def with_client(port: int, test: _coconut.typing.Callable[[Page], None], headers: T.Any=()) -> None:  #224 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #224 (line in Coconut source)
        runClientWith(  #225 (line in Coconut source)
            "127.0.0.1", port, "/websocket/", defaultConnectionOptions, headers,  #226 (line in Coconut source)
            lambda connection: IO(lambda: test(Page(connection)))))  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_client)  #224 (line in Coconut source)
