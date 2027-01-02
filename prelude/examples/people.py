#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf725fbff

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/people.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A list of people to add to, change, and search, in a browser
(Graphics.UI.Threepenny). What depends on what is only said once: the list, the
inputs, and the buttons all follow from a few behaviors.

    python -m prelude.examples.people

This is the CRUD example that comes with Haskell's threepenny-gui.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

import prelude.Graphics.UI.Threepenny as UI  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #14 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #14 (line in Coconut source)
from prelude.Data.Maybe import isJust  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import accumB  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Behavior  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import concatenate  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import defaultConfig  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import filterJust  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import getBody  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import getElement  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import grid  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import laterB  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import _coconut_op_U2b_U3e  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import rumors  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import set  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import sink  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import startGUI  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import stepper  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import string  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import text  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Tidings  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import title  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import unions  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Window  #16 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    Person = _coconut.TypeAliasType("Person", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    Person = _coconut_type_alias('Person', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #40 (line in Coconut source)



class Book(_coconut.NamedTuple("Book", [("next_key", 'int'), ("people", 'T.Mapping[int, Person]')])):  #43 (line in Coconut source)
    """Some people, each with a key, and the key for the next one."""  #44 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('next_key', 'people')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        next_key: int  #43 (line in Coconut source)
        people: T.Mapping[int, Person]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (next_key, people,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def add(self, person: Person) -> Book:  #46 (line in Coconut source)
        return Book(self.next_key + 1, frozendict({**self.people, self.next_key: person}))  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def change(self, key: int, person: Person) -> Book:  #49 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(people=frozendict({**self.people, key: person}))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def remove(self, key: int) -> Book:  #52 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #52 (line in Coconut source)
            people=frozendict(((k, person) for k, person in self.people.items() if k != key)))  #53 (line in Coconut source)


    def matching(self, start: str) -> _coconut.typing.Sequence[int]:  #56 (line in Coconut source)
        """The keys of the people whose last names start with something, by name."""  #57 (line in Coconut source)
        return [key  #59 (line in Coconut source)
            for key, person in sorted(self.people.items(), key=_coconut_base_compose((_coconut.operator.itemgetter((1))), (shown, 0, False)))  #60 (line in Coconut source)
            if shown(person).lower().startswith(start.lower())]  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('next_key', 'people'))  #58 (line in Coconut source)

def shown(person: Person) -> str:  #65 (line in Coconut source)
    return f"{person[1]}, {person[0]}"  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #65 (line in Coconut source)


@do  #68 (line in Coconut source)
@_coconut_lazy_annotated  #69 (line in Coconut source)
async def setup(window: Window) -> UI.UI[Unit]:  #69 (line in Coconut source)
    await set(title, "People", window)  #70 (line in Coconut source)
    create = await ((set)(text, "Create", UI.button))  #71 (line in Coconut source)
    delete = await ((set)(text, "Delete", UI.button))  #72 (line in Coconut source)

    # These are all defined further down, in terms of what's made from them here:
    list_box = await UI.listBox(  #75 (line in Coconut source)
        laterB(lambda: keys), laterB(lambda: selection), laterB(lambda: display))  #76 (line in Coconut source)
    search = await UI.entry(laterB(lambda: searched))  #78 (line in Coconut source)
    first = await UI.entry(laterB(lambda: current).__fmap__(_coconut.operator.itemgetter((0))))  #79 (line in Coconut source)
    last = await UI.entry(laterB(lambda: current).__fmap__(_coconut.operator.itemgetter((1))))  #80 (line in Coconut source)

    searched = await stepper("", rumors(UI.userText(search)))  #82 (line in Coconut source)
    typed: Tidings[Person] = (  #83 (line in Coconut source)
        UI.userText(first).__fmap__(lambda a: lambda b: (a, b)).__ap__(UI.userText(last)))  #84 (line in Coconut source)
    creating, deleting = UI.click(create), UI.click(delete)  #86 (line in Coconut source)

    book = await accumB(Book(0, frozendict()), unions([  #88 (line in Coconut source)
        creating.__fmap__(lambda _: ((lambda _coconut_obj: _coconut_obj.add(("Emil", "Example"))) if TYPE_CHECKING else _coconut.operator.methodcaller("add", ("Emil", "Example")))),  #89 (line in Coconut source)
        filterJust(rumors(typed).__fmap__(lambda person: (  #90 (line in Coconut source)
            selection.value().__fmap__(lambda key: _coconut.operator.methodcaller("change", key, person))))),  #91 (line in Coconut source)
        filterJust(deleting.__fmap__(lambda _: (  #93 (line in Coconut source)
            selection.value().__fmap__(lambda key: _coconut.operator.methodcaller("remove", key)))))  #94 (line in Coconut source)
        ]).__fmap__(concatenate))  #96 (line in Coconut source)

    selection: Behavior[Maybe[int]] = await stepper(nothing, unions([  #98 (line in Coconut source)
        rumors(UI.userSelection(list_box)),  #99 (line in Coconut source)
        deleting.__fmap__(const(nothing)),  #100 (line in Coconut source)
        creating.__fmap__(lambda _: Just(book.value().next_key)),  #101 (line in Coconut source)
        # (someone who isn't in the list any more can't be deleted by mistake)
        rumors(UI.userText(search)).__fmap__(lambda start: selection.value().__bind__(  #103 (line in Coconut source)
            lambda key: Just(key) if key in book.value().matching(start) else nothing))  #104 (line in Coconut source)
        ]).__fmap__(_coconut.operator.itemgetter((0))))  #106 (line in Coconut source)

    keys = book.__fmap__(lambda b: (lambda start: b.matching(start))).__ap__(searched)  #108 (line in Coconut source)
    display = book.__fmap__(lambda b: (lambda key: string(shown(b.people[key]))))  #109 (line in Coconut source)
    current: Behavior[Person] = book.__fmap__(lambda b:  #110 (line in Coconut source)
        (_coconut_lambda_partial(maybe, ("", ""), lambda key: b.people.get(key, ("", "")))  #111 (line in Coconut source)
        )).__ap__(selection)  #112 (line in Coconut source)

    await mapM_(  #114 (line in Coconut source)
        _coconut_partial(sink, UI.enabled, selection.__fmap__(isJust)),  #115 (line in Coconut source)
        [delete, getElement(first), getElement(last)])  #116 (line in Coconut source)
    await (  #118 (line in Coconut source)
        (set)(UI.style, {"width": "14em"},  #122 (line in Coconut source)
        (set)(UI.size, "10",  #121 (line in Coconut source)
        (getElement)(list_box))))  #120 (line in Coconut source)
    return ((_coconut_op_U2b_U3e)(getBody(window), [grid([  #124 (line in Coconut source)
        [string("Search: "), search], [  #125 (line in Coconut source)
            list_box,  #127 (line in Coconut source)
            grid([[string("First name: "), first], [string("Last name: "), last]])], [(_coconut_op_U2b_U3e)(  #128 (line in Coconut source)
        UI.span, [create, delete]),]]),])  #130 (line in Coconut source)
        ).__fmap__(const(()))  #131 (line in Coconut source)



@_coconut_tco  #134 (line in Coconut source)
def main() -> IO[T.Any]:  #134 (line in Coconut source)
    return _coconut_tail_call_of(startGUI)(defaultConfig, setup)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(main)  #134 (line in Coconut source)


if __name__ == "__main__":  #137 (line in Coconut source)
    unIO(main())  #138 (line in Coconut source)
