package com.itsqmet.media_backend.controller;

import java.util.List;

import org.springframework.web.bind.annotation.*;

import com.itsqmet.media_backend.model.Media;
import com.itsqmet.media_backend.repository.MediaRepository;

@RestController
@RequestMapping("/api/media")
public class MediaController {

    private final MediaRepository mediaRepository;

    public MediaController(MediaRepository mediaRepository) {
        this.mediaRepository = mediaRepository;
    }

    @GetMapping
    public List<Media> listar() {
        return mediaRepository.findAll();
    }

    @PostMapping
    public Media crear(@RequestBody Media media) {
        return mediaRepository.save(media);
    }
}