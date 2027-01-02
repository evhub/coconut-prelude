#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9845c71f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/guestbook.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A guestbook: a web application (Web.Scotty) with a form (Text.Digestive,
Lucid), which keeps what guests write in a data type of its own rather than in
a database (Data.Acid). Everything's still there when it's started again.

    python -m prelude.examples.guestbook guestbook 3000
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #11 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #12 (line in Coconut source)
from prelude.Control.Exception import bracket  #13 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import asks  #14 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #15 (line in Coconut source)
from prelude.Control.Monad.State.Class import put  #15 (line in Coconut source)
from prelude.Data.Acid import AcidState  #16 (line in Coconut source)
from prelude.Data.Acid import Query  #16 (line in Coconut source)
from prelude.Data.Acid import Update  #16 (line in Coconut source)
from prelude.Data.Acid import acidEvent  #16 (line in Coconut source)
from prelude.Data.Acid import closeAcidState  #16 (line in Coconut source)
from prelude.Data.Acid import openLocalStateFrom  #16 (line in Coconut source)
from prelude.Data.Acid import query  #16 (line in Coconut source)
from prelude.Data.Acid import update  #16 (line in Coconut source)
from prelude.Data.SafeCopy import base  #26 (line in Coconut source)
from prelude.Data.SafeCopy import deriveSafeCopy  #26 (line in Coconut source)
from prelude.Data.SafeCopy import extension  #26 (line in Coconut source)
from prelude.Lucid import Html  #27 (line in Coconut source)
from prelude.Lucid import blockquote_  #27 (line in Coconut source)
from prelude.Lucid import body_  #27 (line in Coconut source)
from prelude.Lucid import cite_  #27 (line in Coconut source)
from prelude.Lucid import div_  #27 (line in Coconut source)
from prelude.Lucid import doctypehtml_  #27 (line in Coconut source)
from prelude.Lucid import h1_  #27 (line in Coconut source)
from prelude.Lucid import head_  #27 (line in Coconut source)
from prelude.Lucid import p_  #27 (line in Coconut source)
from prelude.Lucid import renderText  #27 (line in Coconut source)
from prelude.Lucid import title_  #27 (line in Coconut source)
from prelude.Network.Wai import Application  #40 (line in Coconut source)
from prelude.System.Environment import getArgs  #41 (line in Coconut source)
from prelude.Text.Digestive import Form  #42 (line in Coconut source)
from prelude.Text.Digestive import View  #42 (line in Coconut source)
from prelude.Text.Digestive import check  #42 (line in Coconut source)
from prelude.Text.Digestive import choice  #42 (line in Coconut source)
from prelude.Text.Digestive import optionalText  #42 (line in Coconut source)
from prelude.Text.Digestive import record  #42 (line in Coconut source)
from prelude.Text.Digestive import text  #42 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import errorList  #45 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import form  #45 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputRadio  #45 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputSubmit  #45 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputText  #45 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import inputTextArea  #45 (line in Coconut source)
from prelude.Text.Digestive.Lucid.Html5 import label  #45 (line in Coconut source)
from prelude.Text.Digestive.Scotty import runForm  #48 (line in Coconut source)
import prelude.Web.Scotty as S  #49 (line in Coconut source)
from prelude.Web.Scotty import ActionM  #50 (line in Coconut source)


# What's kept. The first version of this had nowhere for the town, and what was
#  written down then can still be read:


@deriveSafeCopy(1, base)  #57 (line in Coconut source)
class Entry_v1(_coconut.NamedTuple("Entry_v1", [("name", 'str'), ("message", 'str')])):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('name', 'message')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        name: str  #58 (line in Coconut source)
        message: str  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, message,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'message'))  #58 (line in Coconut source)


@deriveSafeCopy(2, extension(Entry_v1, lambda old: Entry(old.name, nothing, old.message)))  #61 (line in Coconut source)
class Entry(_coconut.NamedTuple("Entry", [("name", 'str'), ("town", 'Maybe[str]'), ("message", 'str')])):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('name', 'town', 'message')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        name: str  #62 (line in Coconut source)
        town: Maybe[str]  #62 (line in Coconut source)
        message: str  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, town, message,) = _coconut.data_field_getters(3)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'town', 'message'))  #62 (line in Coconut source)


@deriveSafeCopy(1, base)  #65 (line in Coconut source)
class Guestbook(_coconut.NamedTuple("Guestbook", [("entries", 'T.List[Entry]')])):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('entries',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        entries: T.List[Entry]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries',))  #66 (line in Coconut source)


@acidEvent  #69 (line in Coconut source)
@do  #70 (line in Coconut source)
@_coconut_lazy_annotated  #71 (line in Coconut source)
async def sign(entry: Entry) -> Update[Guestbook, Unit]:  #71 (line in Coconut source)
    book = await get  #72 (line in Coconut source)
    return put(Guestbook([entry, *book.entries]))  #73 (line in Coconut source)



@acidEvent  #76 (line in Coconut source)
@_coconut_tco  #77 (line in Coconut source)
@_coconut_lazy_annotated  #77 (line in Coconut source)
def latest(n: int) -> Query[Guestbook, T.List[Entry]]:  #77 (line in Coconut source)
    return _coconut_tail_call_of(Query)(asks(_coconut_attritemgetter('entries', (False, (_coconut.slice(None, n))))))  #77 (line in Coconut source)


# The page:



guestForm: Form[str, Entry] = (  #83 (line in Coconut source)
    record(  #84 (line in Coconut source)
        lambda name, town, message, week: Entry(name, town, message),  #85 (line in Coconut source)
        name=(check)("Who are you?", ((lambda _coconut_obj: _coconut_obj.strip()) if TYPE_CHECKING else _coconut.operator.methodcaller("strip")), text()),  #86 (line in Coconut source)
        town=optionalText(),  #87 (line in Coconut source)
        message=(  #88 (line in Coconut source)
            (check)("That's a bit long.", lambda s: len(s) <= 500,  #91 (line in Coconut source)
            (check)("Write something!", ((lambda _coconut_obj: _coconut_obj.strip()) if TYPE_CHECKING else _coconut.operator.methodcaller("strip")),  #90 (line in Coconut source)
            text()))),  #89 (line in Coconut source)
        week=(check)(  #93 (line in Coconut source)
            "Count again.", (_coconut_complex_partial(_coconut.operator.eq, {1: 7}, 2, ())),  #94 (line in Coconut source)
        choice([(n, str(n)) for n in range(5, 9)]))))  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def page(view: View[str], entries: T.List[Entry]) -> Html[Unit]:  #100 (line in Coconut source)
    return _coconut_tail_call_of(doctypehtml_)(  #101 (line in Coconut source)
        head_(title_("Guestbook")),  #102 (line in Coconut source)
        body_(  #103 (line in Coconut source)
            h1_("Guestbook"),  #104 (line in Coconut source)
            form(view, "/", div_(  #105 (line in Coconut source)
                p_(label("name", view, "Name "), inputText("name", view)),  #106 (line in Coconut source)
                errorList("name", view),  #107 (line in Coconut source)
                p_(label("town", view, "Town "), inputText("town", view)),  #108 (line in Coconut source)
                p_(inputTextArea(Just(5), Just(60), "message", view)),  #109 (line in Coconut source)
                errorList("message", view),  #110 (line in Coconut source)
                p_(  #111 (line in Coconut source)
                    "How many days are there in a week? ",  #112 (line in Coconut source)
                    inputRadio(False, "week", view)),  #113 (line in Coconut source)
                errorList("week", view),  #115 (line in Coconut source)
                inputSubmit("Sign"))),  #116 (line in Coconut source)
            *map(shown, entries)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(page)  #100 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def shown(entry: Entry) -> Html[Unit]:  #123 (line in Coconut source)
    return _coconut_tail_call_of(blockquote_)(  #124 (line in Coconut source)
        p_(entry.message),  #125 (line in Coconut source)
        cite_(entry.name + maybe("", (_coconut_left_section(_coconut.operator.add, ", ")), entry.town)))  #126 (line in Coconut source)


# The application:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #123 (line in Coconut source)


@do  #133 (line in Coconut source)
@_coconut_lazy_annotated  #134 (line in Coconut source)
async def guestbook(acid: AcidState[Guestbook]) -> ActionM[Unit]:  #134 (line in Coconut source)
    view, entry = await runForm("guest", guestForm)  #135 (line in Coconut source)
    if (isinstance)(entry, Just):  #136 (line in Coconut source)
        await liftIO(update(acid, sign(entry.x)))  #137 (line in Coconut source)
        return S.redirect("/")  #138 (line in Coconut source)
    entries = await liftIO(query(acid, latest(50)))  #139 (line in Coconut source)
    return S.html(renderText(page(view, entries)))  #140 (line in Coconut source)



@_coconut_tco  #143 (line in Coconut source)
def routes(acid: AcidState[Guestbook]) -> S.ScottyM[Unit]:  #143 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(S.get("/", guestbook(acid)), S.post("/", guestbook(acid)))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(routes)  #143 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def application(  #147 (line in Coconut source)
    acid: AcidState[Guestbook]  #148 (line in Coconut source)
    ) -> IO[Application]:  #149 (line in Coconut source)
    return _coconut_tail_call_of(S.scottyApp)(routes(acid))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(application)  #147 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def withGuestbook(directory: str, use: _coconut.typing.Callable[[AcidState[Guestbook]], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #152 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(openLocalStateFrom(directory, Guestbook([])), closeAcidState, use)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withGuestbook)  #152 (line in Coconut source)


@do  #156 (line in Coconut source)
@_coconut_lazy_annotated  #157 (line in Coconut source)
async def main() -> IO[Unit]:  #157 (line in Coconut source)
    args = await getArgs  #158 (line in Coconut source)
    _coconut_case_match_to_0 = args  #159 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #160 (line in Coconut source)
        _coconut_match_set_name_directory = _coconut.unmatched  #160 (line in Coconut source)
        _coconut_match_set_name_port = _coconut.unmatched  #160 (line in Coconut source)
        directory = _coconut.unmatched  #160 (line in Coconut source)
        port = _coconut.unmatched  #160 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #160 (line in Coconut source)
        _coconut_match_set_name_directory = _coconut_case_match_to_0[0]  #160 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_case_match_to_0[1]  #160 (line in Coconut source)
        _coconut_case_match_check_0 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_0:  #160 (line in Coconut source)
        directory = _coconut_match_set_name_directory  #160 (line in Coconut source)
        port = _coconut_match_set_name_port  #160 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #160 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [directory, port]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
        return withGuestbook(directory, _coconut_base_compose(routes, (_coconut_partial(S.scotty, int(port)), 0, False)))  #161 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
        return putStrLn("Usage: guestbook DIRECTORY PORT")  #163 (line in Coconut source)



if __name__ == "__main__":  #166 (line in Coconut source)
    unIO(main())  #167 (line in Coconut source)
