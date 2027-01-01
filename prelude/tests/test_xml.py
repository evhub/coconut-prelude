#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c0027be

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_xml.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.XML.Types and Text.XML."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (every name)  #5 (line in Coconut source)
from prelude import *  # NOQA (every name)  #5 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #5 (line in Coconut source)
from prelude import _coconut_op_U3e_U3d_U3e  #6 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #6 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #6 (line in Coconut source)
import prelude.Data.Conduit.Combinators as C  #7 (line in Coconut source)
import prelude.Data.XML.Types as X  #8 (line in Coconut source)
import prelude.Text.XML.Stream.Parse as P  #9 (line in Coconut source)
import prelude.Text.XML.Stream.Render as R  #10 (line in Coconut source)
import prelude.Text.XML.Unresolved as U  #11 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #12 (line in Coconut source)
from prelude.Data.Conduit import runConduitPure  #12 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #13 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import ParseError  #14 (line in Coconut source)
from prelude.Data.XML.Types import Name  #15 (line in Coconut source)
from prelude.Data.XML.Types import toName  #15 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.XML")  # NOQA (every name)  #16 (line in Coconut source)
from prelude.Text.XML import *  # NOQA (every name)  #16 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every name)  #16 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Text.XML.Cursor")  # NOQA (every name)  #17 (line in Coconut source)
from prelude.Text.XML.Cursor import *  # NOQA (every name)  #17 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (every name)  #17 (line in Coconut source)
from prelude.Text.XML.Cursor import _coconut_op_U24_U2f_U2f  #18 (line in Coconut source)
from prelude.Text.XML.Cursor import _coconut_op_U26_U2f  #18 (line in Coconut source)
from prelude.Text.XML.Cursor import _coconut_op_U26_U2f_U2f  #18 (line in Coconut source)
from prelude.Text.XML.Cursor import _coconut_op_U26_U7c  #18 (line in Coconut source)
from prelude.Text.XML.Cursor import _coconut_op_U24_U2f  #18 (line in Coconut source)
from prelude.base.io import unIO  #25 (line in Coconut source)
from prelude.tests.helpers import raised  #26 (line in Coconut source)

PS = ParseSettings  #28 (line in Coconut source)
RS = RenderSettings  #29 (line in Coconut source)
COMPACT = RS(rsXMLDeclaration=False)  #30 (line in Coconut source)


def root(text: str) -> Element:  #33 (line in Coconut source)
    return parseText_(PS(), text).documentRoot  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(root)  #33 (line in Coconut source)


def test_names() -> None:  #36 (line in Coconut source)
    name = toName("{http://x}a")  #37 (line in Coconut source)
    assert (  #38 (line in Coconut source)
        name == Name("a", Just("http://x"), Just("p")) == "{http://x}a" and name != "a")  #39 (line in Coconut source)
    assert {name, Name("b")} == {"{http://x}a", "b"}  #41 (line in Coconut source)
    assert sorted([name, Name("b"), Name("a")]) == ["a", "b", "{http://x}a"]  #42 (line in Coconut source)
    assert (isinstance)(raised(lambda: toName("{x")), ValueError)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #36 (line in Coconut source)


def test_parse() -> None:  #46 (line in Coconut source)
    document = parseText_(PS(), """<?xml version="1.0"?>
<!DOCTYPE a SYSTEM "a.dtd">
<!-- before --><?style x="1"?>
<a href='/?x=1&amp;y="2"' b="&#65;&#x42;">1 &lt; <b/>two\r\nlines<![CDATA[<raw>]]><!--c--></a>
<!-- after -->""")  #51 (line in Coconut source)
    assert document.documentPrologue == Prologue((),  #52 (line in Coconut source)
        Just(Doctype("a", Just(SystemID("a.dtd")))),  #54 (line in Coconut source)
        (MiscComment(" before "), MiscInstruction(Instruction("style", 'x="1"'))))  #55 (line in Coconut source)
    assert document.documentRoot == Element(  #57 (line in Coconut source)
        "a",  #58 (line in Coconut source)
        {"href": '/?x=1&y="2"', "b": "AB"},  #59 (line in Coconut source)
        ["1 < ", Element("b"), "two\nlines<raw>", NodeComment("c")])  #60 (line in Coconut source)
    assert document.documentEpilogue == (MiscComment(" after "),)  #62 (line in Coconut source)
    assert document.documentRoot.elementAttributes["b"] == "AB", TYPE_CHECKING or _coconut_assert_msg('document.documentRoot.elementAttributes["b"] == "AB"', 'document.documentRoot.elementAttributes["b"]', document.documentRoot.elementAttributes["b"])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse)  #46 (line in Coconut source)


def test_namespaces() -> None:  #66 (line in Coconut source)
    found = root('<a xmlns="u" xmlns:p="v" x="1" p:y="2"><p:b/><c xmlns=""/></a>')  #67 (line in Coconut source)
    assert found == Element(  #68 (line in Coconut source)
        "{u}a", {"x": "1", "{v}y": "2"}, [Element("{v}b"), Element("c")])  #69 (line in Coconut source)
    rendered = renderText(COMPACT, Document(Prologue(), found))  #71 (line in Coconut source)
    assert rendered == '<a xmlns:p="v" x="1" p:y="2" xmlns="u"><p:b/><c xmlns=""/></a>'.replace(  #72 (line in Coconut source)
        'xmlns:p="v" x="1" p:y="2" xmlns="u"', 'x="1" xmlns:p="v" p:y="2" xmlns="u"')  #73 (line in Coconut source)
    assert root(rendered) == found  #75 (line in Coconut source)
    given = RS(rsXMLDeclaration=False, rsNamespaces=[("q", "v"),])  #76 (line in Coconut source)
    assert renderText(given, Document(Prologue(), Element("a"))) == '<a xmlns:q="v"/>'  #77 (line in Coconut source)
    retained = P.ParseSettings(psRetainNamespaces=True)  #78 (line in Coconut source)
    assert parseText_(retained, '<a xmlns:p="v"/>').documentRoot.elementAttributes == {  #79 (line in Coconut source)
        "xmlns:p": "v"}  #80 (line in Coconut source)
    assert root('<a xml:lang="en"/>').elementAttributes == {  #82 (line in Coconut source)
        "{http://www.w3.org/XML/1998/namespace}lang": "en"}  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_namespaces)  #66 (line in Coconut source)


def test_entities() -> None:  #87 (line in Coconut source)
    assert root('<!DOCTYPE a [<!ENTITY x "1 <b>&y;</b>"> <!-- ]> --> <!ENTITY y "2">]><a c="&y;">&x;</a>') == (  #88 (line in Coconut source)
        Element("a", {"c": "2"}, ["1 ", Element("b", {}, ["2",])]))  #89 (line in Coconut source)
    _coconut_case_match_to_0 = parseText(PS(), '<a b="&one;">&two;</a>')  #91 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #92 (line in Coconut source)
        err = _coconut.unmatched  #92 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #92 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #92 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #92 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #92 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, UnresolvedEntityException if TYPE_CHECKING or _coconut_type(UnresolvedEntityException) is _coconut_type else _coconut_checkable(UnresolvedEntityException)):  #92 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, UnresolvedEntityException, 'UnresolvedEntityException', 0)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #92 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #92 (line in Coconut source)
    if _coconut_case_match_check_0:  #92 (line in Coconut source)
        err = _coconut_match_set_name_err  #92 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            assert _coconut.isinstance(err, UnresolvedEntityException)  #92 (line in Coconut source)
        assert err.args == (frozenset({"one", "two"}),)  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
        assert False  #95 (line in Coconut source)
    assert parseText_(PS(psDecodeEntities=decodeHtmlEntities), "<a>&nbsp;&eacute;</a>").documentRoot.elementNodes == [  #96 (line in Coconut source)
        NodeContent("\xa0é"),]  #97 (line in Coconut source)
    # an entity that has itself in it, and ones that grow
    laughs = "".join([f'<!ENTITY l{i + 1} "{f"&l{i};" * 10}">' for i in range(20)])  #100 (line in Coconut source)
    for_all = [  #101 (line in Coconut source)
        parseText(PS(), text)  #102 (line in Coconut source)
        for text in (  #103 (line in Coconut source)
            '<!DOCTYPE a [<!ENTITY x "&x;">]><a>&x;</a>',  #104 (line in Coconut source)
            f'<!DOCTYPE a [<!ENTITY l0 "ha">{laughs}]><a>&l20;</a>',  #105 (line in Coconut source)
            f'<!DOCTYPE a [<!ENTITY l0 "">{laughs}]><a>&l20;</a>')]  #106 (line in Coconut source)
    assert all(  #109 (line in Coconut source)
        ((isinstance)(found, Left) and (isinstance)(found.x, UnresolvedEntityException)  #110 (line in Coconut source)
        for found in for_all))  #111 (line in Coconut source)
    ignoring = PS(psIgnoreInternalEntityDeclarations=True)  #113 (line in Coconut source)
    assert (  #114 (line in Coconut source)
        (isinstance)(parseText(ignoring, '<!DOCTYPE a [<!ENTITY x "1">]><a>&x;</a>'), Left))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_entities)  #87 (line in Coconut source)


def test_errors() -> None:  #119 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def error(text: str) -> str:  #120 (line in Coconut source)
        return _coconut_tail_call_of(either)(  #121 (line in Coconut source)
            lambda err: f"{type(err).__name__}: {err}", const("fine"), parseText(PS(), text))  #122 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error, None, lambda: {"str": lambda: str})  #120 (line in Coconut source)


    assert [error(text) for text in ("<a>", "", "<a/><b/>", "<a></b>", "x<a/>")] == [  #125 (line in Coconut source)
        "MissingEndElement: Expected end element for: a, but received: EventEndDocument()",  #126 (line in Coconut source)
        "MissingRootElement: Missing root element",  #127 (line in Coconut source)
        "ContentAfterRoot: 1:5 (4)-1:9 (8): Found content after root element: "  #128 (line in Coconut source)
        + repr(X.EventBeginElement(Name("b"), [])),  #129 (line in Coconut source)
        "MissingEndElement: 1:4 (3)-1:8 (7): Expected end element for: a, but received: "  #130 (line in Coconut source)
        + repr(X.EventEndElement(Name("b"))),  #131 (line in Coconut source)
        "ContentAfterRoot: 1:1 (0)-1:2 (1): Found content after root element: "  #132 (line in Coconut source)
        + repr(X.EventContent(X.ContentText("x")))]  #133 (line in Coconut source)
    bad = [  #135 (line in Coconut source)
        "<a b=1/>",  #136 (line in Coconut source)
        "<a>&</a>",  #137 (line in Coconut source)
        "<a>&#0;</a>",  #138 (line in Coconut source)
        "<a><!-- </a>",  #139 (line in Coconut source)
        "<a",  #140 (line in Coconut source)
        "<a b='<'/>",  #141 (line in Coconut source)
        "<?xml version='1.0' ?><a>\n &#xFFFF;</a>",  #142 (line in Coconut source)
        "<a><![CDATA[</a>", "<!DOCTYPE><a/>"]  #143 (line in Coconut source)
    assert ([  #145 (line in Coconut source)
            type(found.x) if (isinstance)(found, Left) else found  #147 (line in Coconut source)
            for found in map(_coconut_partial(parseText, PS()), bad)]  #148 (line in Coconut source)
        == [ParseError,] * len(bad))  #150 (line in Coconut source)
    assert error(bad[6]).startswith("ParseError: 2:2 (27)")  #152 (line in Coconut source)
    fixing = PS(psDecodeIllegalCharacters=const(Just("?")))  #153 (line in Coconut source)
    assert parseText_(fixing, "<a>&#0;</a>").documentRoot.elementNodes == [  #154 (line in Coconut source)
        NodeContent("?"),]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #119 (line in Coconut source)


def test_encodings() -> None:  #159 (line in Coconut source)
    text = "<a>é€</a>"  #160 (line in Coconut source)
    declared = '<?xml version="1.0" encoding="iso-8859-1"?><a>é</a>'  #161 (line in Coconut source)
    documents = [  #162 (line in Coconut source)
        text.encode(), text.encode("utf-16"), "\ufeff".encode() + text.encode(),  #163 (line in Coconut source)
        ('<?xml version="1.0"?>' + text).encode("utf-16-le"),  #164 (line in Coconut source)
        ("\ufeff" + text).encode("utf-32-be")]  #165 (line in Coconut source)
    assert (  #167 (line in Coconut source)
        [parseLBS_(PS(), document).documentRoot for document in documents]  #168 (line in Coconut source)
        == [Element("a", {}, ["é€",]),] * 5)  #169 (line in Coconut source)
    assert parseLBS_(PS(), declared.encode("latin-1")).documentRoot == Element(  #171 (line in Coconut source)
        "a", {}, ["é",])  #172 (line in Coconut source)
    # the same a byte at a time
    streamed = [  #175 (line in Coconut source)
        runConduit((_coconut_op_U2e_U7c)(  #176 (line in Coconut source)
            C.yieldMany((document[i:i + 1] for i in range(len(document)))),  #177 (line in Coconut source)
            sinkDoc(PS())))  #178 (line in Coconut source)
        for document in [*documents, declared.encode("latin-1")]]  #180 (line in Coconut source)
    assert [unIO(m).documentRoot for m in streamed] == [Element("a", {}, ["é€",]),] * 5 + [  #182 (line in Coconut source)
        Element("a", {}, ["é",]),]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encodings)  #159 (line in Coconut source)


def test_render() -> None:  #187 (line in Coconut source)
    document = Document(  #188 (line in Coconut source)
        Prologue((), Just(Doctype("html", Just(PublicID("p", "u"))))),  #189 (line in Coconut source)
        Element(  #190 (line in Coconut source)
            "p",  #191 (line in Coconut source)
            {"class": 'x "y" <z>'}, [  #192 (line in Coconut source)
                "Hi,  ",  #194 (line in Coconut source)
                Element("em", {}, ["you & 'me'",]),  #195 (line in Coconut source)
                NodeInstruction(Instruction("a", "b"))]))  #196 (line in Coconut source)
    assert renderText(RS(), document) == (  #200 (line in Coconut source)
        '<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html PUBLIC "p" "u">'  #201 (line in Coconut source)
        + '<p class="x &quot;y&quot; &lt;z>">Hi,  <em>you &amp; \'me\'</em><?a b?></p>')  #202 (line in Coconut source)
    assert renderText(COMPACT._replace(rsPretty=True), document) == """\
<!DOCTYPE html PUBLIC "p" "u">
<p class="x &quot;y&quot; &lt;z>">
    Hi,
    <em>
        you &amp; 'me'
    </em>
    <?a b?>
</p>
"""  #213 (line in Coconut source)
    assert renderText(COMPACT._replace(rsUseCDATA=const(True)), Document(Prologue(), Element("a", {}, ["<]]>",]))) == (  #214 (line in Coconut source)
        "<a><![CDATA[<]]]]><![CDATA[>]]></a>")  #215 (line in Coconut source)
    ordered = COMPACT._replace(rsAttrOrder=orderAttrs([("a", ["z", "y"]),]))  #217 (line in Coconut source)
    assert renderText(ordered, Document(Prologue(), Element("a", {"b": "1", "y": "2", "a": "3", "z": "4"}))) == (  #218 (line in Coconut source)
        '<a z="4" y="2" a="3" b="1"/>')  #219 (line in Coconut source)
    spaces = Element("a", {"b": "1\n2\t\r3"}, ["\r\n",])  #221 (line in Coconut source)
    assert root(renderText(COMPACT, Document(Prologue(), spaces))) == spaces  #222 (line in Coconut source)
    assert (  #223 (line in Coconut source)
        renderLBS(COMPACT, Document(Prologue(), Element("a", {}, ["é",])))  #224 (line in Coconut source)
        == "<a>é</a>".encode())  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_render)  #187 (line in Coconut source)


def test_deep() -> None:  #229 (line in Coconut source)
    depth = 5000  #230 (line in Coconut source)
    document = parseText_(PS(), "<a>" * depth + "</a>" * depth)  #231 (line in Coconut source)
    assert renderText(COMPACT, document) == "<a>" * (depth - 1) + "<a/>" + "</a>" * (  #232 (line in Coconut source)
        depth - 1)  #233 (line in Coconut source)
    assert len(descendant(fromDocument(document))) == depth - 1  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep)  #229 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #238 (line in Coconut source)
    path = str(tmp_path / "a.xml")  #239 (line in Coconut source)
    document = Document(Prologue(), Element("a", {}, ["b",]))  #240 (line in Coconut source)
    unIO(writeFile(RS(), path, document))  #241 (line in Coconut source)
    assert unIO(readFile(PS(), path)) == document  #242 (line in Coconut source)
    unIO(U.writeFile(RS(), path, U.parseText_(PS(), "<a>&b;</a>")))  #243 (line in Coconut source)
    err = raised(lambda: unIO(readFile(PS(), path)))  #244 (line in Coconut source)
    assert (isinstance)(err, XMLException) and str(err).endswith("Unresolved entities: b")  #245 (line in Coconut source)
    assert unIO(U.readFile(PS(), path)).documentRoot == X.Element(  #246 (line in Coconut source)
        Name("a"), [], [X.NodeContent(X.ContentEntity("b")),])  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #238 (line in Coconut source)


PAGE = """
<html><body><ul id="1"><li><a href="/one">One</a></li><li>Two <b><a href="/two">2</a></b></li></ul>
<p>Not <a href="/three">in it</a></p></body></html>"""  #253 (line in Coconut source)


def test_cursor() -> None:  #256 (line in Coconut source)
    page = fromDocument(parseText_(PS(), PAGE))  #257 (line in Coconut source)
    links = (((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)(  #258 (line in Coconut source)
        descendant, element("li")), child), element("a")), attribute("href")))(page))  #260 (line in Coconut source)
    assert (  #262 (line in Coconut source)
        links  #263 (line in Coconut source)
        == ["/one",] == (_coconut_op_U24_U2f_U2f)(  #264 (line in Coconut source)
        page, ((_coconut_op_U3e_U3d_U3e)((_coconut_op_U26_U2f)(element("li"), element("a")), attribute("href")))))  #265 (line in Coconut source)
    assert (_coconut_op_U24_U2f_U2f)(page, ((_coconut_op_U26_U7c)((_coconut_op_U26_U2f_U2f)(element("li"), element("a")), (lambda a: "".join((_coconut_op_U24_U2f)(a, content)))))) == [  #267 (line in Coconut source)
        "One", "2"]  #268 (line in Coconut source)
    [b] = (  #270 (line in Coconut source)
        (list)(  #273 (line in Coconut source)
        (filter)(_coconut_base_compose(element("b"), (boolean, 0, False)),  #272 (line in Coconut source)
        descendant(page))))  #271 (line in Coconut source)
    assert [at.node.element.elementName.nameLocalName for at in ancestor(b) if (isinstance)(at.node, NodeElement)] == [  #275 (line in Coconut source)
        "li", "ul", "body", "html"]  #276 (line in Coconut source)
    tags = lambda cursors: [  #278 (line in Coconut source)
        at.node.element.elementName.nameLocalName  #279 (line in Coconut source)
        for at in cursors  #280 (line in Coconut source)
        if (isinstance)(at.node, NodeElement)]  #281 (line in Coconut source)
    assert (tags(preceding(b)), tags(following(b))) == (["a", "li"], ["p", "a"])  #283 (line in Coconut source)
    assert (tags(parent(b)), precedingSibling(b)[0].node, followingSibling(b)) == (  #284 (line in Coconut source)
        ["li",], NodeContent("Two "), [])  #285 (line in Coconut source)
    assert (_coconut_op_U24_U2f_U2f)(page, ((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)(laxElement("UL"), hasAttribute("id")), attributeIs("id", "1")), laxAttribute("ID")))) == [  #287 (line in Coconut source)
        "1",]  #288 (line in Coconut source)
    assert parent(cut(b)) == [] and len((orSelf(descendant))(b)) == 3  #290 (line in Coconut source)
    err = ValueError("none")  #291 (line in Coconut source)
    assert ((bind)(Right(1), (lambda _: force(err, (_coconut_op_U24_U2f_U2f)(page, element("nope")))))) == Left(err)  #292 (line in Coconut source)
    assert forceM(ValueError(), [Just(1),]) == Just(1)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cursor)  #256 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("age", 'int'), ("name", 'str')])):  #296 (line in Coconut source)
    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('age', 'name')  #296 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        age: int  #296 (line in Coconut source)
        name: str  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (age, name,) = _coconut.data_field_getters(2)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('age', 'name'))  #296 (line in Coconut source)


def test_stream_parse() -> None:  #299 (line in Coconut source)
    parse_person = P.tag_(  #300 (line in Coconut source)
        "person",  #301 (line in Coconut source)
        P.requireAttr("age"),  #302 (line in Coconut source)
        lambda age: (fmap)(lambda name: Person(int(age), name), P.content))  #303 (line in Coconut source)
    parse_people = P.tagNoAttr("people", P.many(parse_person))  #305 (line in Coconut source)

    @_coconut_tco  #307 (line in Coconut source)
    def parse(p: T.Any, text: bytes) -> T.Any:  #307 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(  #307 (line in Coconut source)
            runConduit((_coconut_op_U2e_U7c)(P.parseLBS(PS(), text), P.force("people required", p))))  #308 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "bytes": lambda: bytes})  #307 (line in Coconut source)


    people = (  #311 (line in Coconut source)
        b'<?xml version="1.0"?>\n<people> <person age="25">Michael</person> <person age="2">Eliezer</person> </people>')  #312 (line in Coconut source)
    assert parse(parse_people, people) == [Person(25, "Michael"), Person(2, "Eliezer")]  #314 (line in Coconut source)
    err = raised(lambda: parse(parse_people, b"<nobody/>"))  #315 (line in Coconut source)
    assert (  #316 (line in Coconut source)
        (isinstance)(err, P.XmlException)  #317 (line in Coconut source)
        and str(err) == "Error while parsing XML: people required")  #318 (line in Coconut source)
    assert (  #320 (line in Coconut source)
        (isinstance)(  #322 (line in Coconut source)
        raised(lambda: parse(parse_people, b"<people><dog/></people>")),  #321 (line in Coconut source)
        P.InvalidEndElement))  #322 (line in Coconut source)
    skipping = P.tagIgnoreAttrs("people", P.manySkipping(parse_person))  #324 (line in Coconut source)
    assert parse(skipping, b'<people x="1"><dog><cat/></dog>hi<person age="1">A</person>.</people>') == [  #325 (line in Coconut source)
        Person(1, "A"),]  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stream_parse)  #299 (line in Coconut source)


def test_stream_combinators() -> None:  #330 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    def parse(p: T.Any, text: str) -> T.Any:  #331 (line in Coconut source)
        return _coconut_tail_call_of(runConduitPure)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(  #331 (line in Coconut source)
            C.yieldMany([text,]), P.parseText(PS())), p))  #332 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "str": lambda: str})  #331 (line in Coconut source)


    @_coconut_tco  #335 (line in Coconut source)
    def taken(p: T.Any, text: str) -> T.Any:  #335 (line in Coconut source)
        return _coconut_tail_call_of(parse)((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(  #335 (line in Coconut source)
            p, R.renderText(COMPACT)), C.fold), text)  #336 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(taken, None, lambda: {"T": lambda: T, "str": lambda: str})  #335 (line in Coconut source)


    either_of = P.choose(  #339 (line in Coconut source)
        [P.tagNoAttr("a", P.content), P.tagNoAttr(P.anyOf(["b", "c"]), pure("other"))])  #340 (line in Coconut source)
    assert [parse(either_of, text) for text in ("<a>1<!-- --> 2</a>", "<c/>", "<d/>")] == [  #342 (line in Coconut source)
        Just("1 2"), Just("other"), nothing]  #343 (line in Coconut source)
    assert (  #345 (line in Coconut source)
        taken(P.takeTree("a", P.ignoreAttrs), "<a><b>1</b><a/></a>")  #346 (line in Coconut source)
        == "<a><b>1</b><a/></a>")  #347 (line in Coconut source)
    assert (  #349 (line in Coconut source)
        taken(  #350 (line in Coconut source)
            P.tagNoAttr("a", (_coconut_op_U3e_U3e_U3e)(P.ignoreTree("b", P.ignoreAttrs), P.takeAnyTreeContent)),  #351 (line in Coconut source)
            "<a><b>1</b><c/></a>")  #352 (line in Coconut source)
        == "<c/>")  #354 (line in Coconut source)
    both = P.tag_(  #356 (line in Coconut source)
        "a", (_coconut_op_U3c_U2a_U3e)(fmap(lambda x: lambda y: (x, y), P.attr("x")), P.optionalAttr("y")), lambda x: pure(x))  #357 (line in Coconut source)
    assert parse(both, '<a y="1"/>') == Just((nothing, Just("1")))  #359 (line in Coconut source)
    assert parse(both, '<a z="1"/>') == nothing  #360 (line in Coconut source)
    named = P.tag(  #361 (line in Coconut source)
        P.matching(lambda name: name.nameLocalName.startswith("h")),  #362 (line in Coconut source)
        lambda name: pure(name),  #363 (line in Coconut source)
        lambda name: pure(name))  #364 (line in Coconut source)
    assert parse(named, "<h1/>") == Just(Name("h1"))  #366 (line in Coconut source)
    assert taken(P.tagNoAttr("a", P.manyYield(P.tagNoAttr("b", (fmap)(lambda x: X.EventComment(x), P.content)))), "<a><b>1</b><b/></a>") == (  #367 (line in Coconut source)
        "<!--1--><!---->")  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stream_combinators)  #330 (line in Coconut source)


def test_stream_render() -> None:  #372 (line in Coconut source)
    link = R.tag(  #373 (line in Coconut source)
        "a", (_coconut_op_U3c_U3e)(  #374 (line in Coconut source)
        R.attr("href", "/?x=1&y=2"), R.optionalAttr("id", nothing)),  #375 (line in Coconut source)
        R.content("1 < 2"))  #376 (line in Coconut source)
    assert runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(R.document(link), R.renderText(RS())), C.fold)) == (  #378 (line in Coconut source)
        '<?xml version="1.0" encoding="UTF-8"?><a href="/?x=1&amp;y=2">1 &lt; 2</a>')  #379 (line in Coconut source)
    assert (  #381 (line in Coconut source)
        runConduitPure((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(  #382 (line in Coconut source)
            R.document(R.tag("a", mempty, pure(()))), R.renderBytes(COMPACT)), C.fold))  #383 (line in Coconut source)
        == b"<a/>")  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stream_render)  #372 (line in Coconut source)


def test_types() -> None:  #389 (line in Coconut source)
    element = U.parseText_(PS(), '<a b="&c;d">1<e/>&f;</a>').documentRoot  #390 (line in Coconut source)
    assert (X.attributeText("b", element), X.elementText(element)) == (  #391 (line in Coconut source)
        Just("&c;d"), ["1", "&", "f", ";"])  #392 (line in Coconut source)
    assert ((_coconut_op_U3e_U3e_U3e_U3d)(X.elementChildren(element), _coconut_partial(X.isNamed, "e"))) == [  #394 (line in Coconut source)
        X.Element(Name("e"))._replace(elementAttributes=[], elementNodes=[]),]  #395 (line in Coconut source)
    assert (  #397 (line in Coconut source)
        X.hasAttribute("b", element) == [element,]  #398 (line in Coconut source)
        and X.hasAttributeText("b", ((lambda _coconut_obj: _coconut_obj.startswith("x")) if TYPE_CHECKING else _coconut.operator.methodcaller("startswith", "x")), element) == [])  #399 (line in Coconut source)
    assert fromXMLElement(element) == Left(frozenset({"c", "f"}))  #401 (line in Coconut source)
    ours = root("<a b='1'>2<!--3--></a>")  #402 (line in Coconut source)
    assert fromXMLElement(toXMLElement(ours)) == Right(ours)  #403 (line in Coconut source)
    events = U.toEvents(U.parseText_(PS(), "<!DOCTYPE a><a>1</a>"))  #404 (line in Coconut source)
    assert (  #405 (line in Coconut source)
        events[1:3] == [X.EventBeginDoctype("a", nothing), X.EventEndDoctype()]  #406 (line in Coconut source)
        and len(events) == 7)  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #389 (line in Coconut source)
